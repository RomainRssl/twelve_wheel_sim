/*
 * Twelve Wheel Sim — firmware de test pour la simulation Wokwi (phase 2)
 *
 * Ce qui est simulé :
 *   - 3 encodeurs à clic (MGU, ERS, MIX) -> réglage 1 à 12
 *   - 3 anneaux de 12 LED en série -> jauge du réglage de chaque encodeur
 *   - 3 potentiomètres à glissière -> palettes à capteur Hall (2 embrayages + 1 palette de vitesse)
 *   - 5 boutons -> DRS, BOX, PIT, R, N
 *   - commandes série (MGU=7, RPM=96, ...) -> données du jeu, comme les enverra SimHub
 *
 * Tout l'état des commandes s'affiche dans la console série (115200 bauds).
 *
 * Différences avec le volant final :
 *   - les clics d'encodeurs et les boutons sont câblés en direct (sur le volant : matrice via MCP23017) ;
 *   - pas de manette USB HID ni de SimHub : la simulation n'a pas de liaison USB vers le PC.
 *
 * Broches (identiques à docs/architecture.md, sauf mention « sim ») :
 *   ENC1 MGU : A=10, B=11      ENC2 ERS : A=12, B=13      ENC3 MIX : A=14, B=15
 *   Clics encodeurs (sim) : 16, 17, 18
 *   Anneaux LED (chaîne B) : 9
 *   Palettes Hall (ADC1) : 1, 2, 4
 *   Boutons (sim) : 38, 39, 40, 41, 42
 */

#include <Adafruit_NeoPixel.h>

// ---------------------------------------------------------------------------
// Réglages généraux
// ---------------------------------------------------------------------------
const uint8_t  LED_PIN        = 9;
const uint8_t  LEDS_PER_RING  = 12;
const uint8_t  RING_COUNT     = 3;
// Simulation : pleine luminosité, sinon Wokwi affiche les LED presque noires.
// Sur le volant, on redescendra vers 60 pour limiter le courant.
const uint8_t  LED_BRIGHTNESS = 255;
const uint8_t  LEVEL_MIN      = 1;
const uint8_t  LEVEL_MAX      = 12;
const uint32_t DEBOUNCE_MS    = 20;

Adafruit_NeoPixel rings(LEDS_PER_RING * RING_COUNT, LED_PIN, NEO_GRB + NEO_KHZ800);

// ---------------------------------------------------------------------------
// Encodeurs : décodage en quadrature par interruption
// ---------------------------------------------------------------------------
struct Encoder {
  const char* name;
  uint8_t pinA, pinB, pinSw;
  uint8_t defaultLevel;
  volatile uint8_t lastState;
  volatile int8_t  steps;      // transitions accumulées depuis la position de repos
  volatile int8_t  detents;    // crans complets en attente de traitement
  int level;
  // clic
  bool swStable;
  bool swLastRead;
  uint32_t swChangedAt;
};

Encoder encoders[RING_COUNT] = {
  {"MGU", 10, 11, 16, 4, 3, 0, 0, 4, true, true, 0},
  {"ERS", 12, 13, 17, 3, 3, 0, 0, 3, true, true, 0},
  {"MIX", 14, 15, 18, 8, 3, 0, 0, 8, true, true, 0},
};

// Table de décodage : index = (état précédent << 2) | état actuel
const int8_t QUAD_TABLE[16] = {0, -1, 1, 0, 1, 0, 0, -1, -1, 0, 0, 1, 0, 1, -1, 0};

void IRAM_ATTR readEncoder(Encoder &e) {
  uint8_t state = (digitalRead(e.pinA) << 1) | digitalRead(e.pinB);
  e.steps += QUAD_TABLE[(e.lastState << 2) | state];
  e.lastState = state;
  // Retour en position de repos (A et B à 1) : on valide un cran si le sens est clair.
  // Robuste aux encodeurs qui font 2 ou 4 transitions par cran.
  if (state == 0b11) {
    if (e.steps >= 2) e.detents++;
    else if (e.steps <= -2) e.detents--;
    e.steps = 0;
  }
}
void IRAM_ATTR isrEnc0() { readEncoder(encoders[0]); }
void IRAM_ATTR isrEnc1() { readEncoder(encoders[1]); }
void IRAM_ATTR isrEnc2() { readEncoder(encoders[2]); }

// ---------------------------------------------------------------------------
// Boutons
// ---------------------------------------------------------------------------
struct Button {
  const char* name;
  uint8_t pin;
  bool stable;      // true = relâché (pull-up)
  bool lastRead;
  uint32_t changedAt;
};

Button buttons[] = {
  {"DRS", 38, true, true, 0},
  {"BOX", 39, true, true, 0},
  {"PIT", 40, true, true, 0},
  {"R",   41, true, true, 0},
  {"N",   42, true, true, 0},
};
const uint8_t BUTTON_COUNT = sizeof(buttons) / sizeof(buttons[0]);

// ---------------------------------------------------------------------------
// Palettes (capteurs Hall simulés par des potentiomètres)
// ---------------------------------------------------------------------------
struct Paddle {
  const char* name;
  uint8_t pin;
  bool isAxis;        // true = embrayage (axe 0-100 %), false = palette tout-ou-rien
  int lastPercent;
  bool pressed;
};

Paddle paddles[] = {
  {"Embrayage G",   1, true,  -1, false},
  {"Embrayage D",   2, true,  -1, false},
  {"Palette +",     4, false, -1, false},
};
const uint8_t PADDLE_COUNT = sizeof(paddles) / sizeof(paddles[0]);

const int AXIS_DEADZONE_LOW  = 3;    // % ignorés en bas de course
const int AXIS_DEADZONE_HIGH = 97;   // au-delà : 100 %
const int PADDLE_ON_PERCENT  = 60;   // seuil d'appui d'une palette tout-ou-rien
const int PADDLE_OFF_PERCENT = 40;   // seuil de relâchement (hystérésis)

// ---------------------------------------------------------------------------
// Affichage de la jauge sur un anneau
// ---------------------------------------------------------------------------
uint32_t gaugeColor(uint8_t index) {
  // index 0..11 : vert -> jaune -> rouge
  if (index < 5) return rings.Color(0, 255, 0);
  if (index < 9) return rings.Color(255, 170, 0);
  return rings.Color(255, 0, 0);
}

void drawRing(uint8_t ring, int level) {
  uint16_t first = ring * LEDS_PER_RING;
  for (uint8_t i = 0; i < LEDS_PER_RING; i++) {
    uint32_t c = (i < level) ? gaugeColor(i) : rings.Color(8, 8, 8);  // éteint = veille très faible
    rings.setPixelColor(first + i, c);
  }
}

// ---------------------------------------------------------------------------
// Données « jeu » reçues sur le port série (comme les enverra SimHub)
// ---------------------------------------------------------------------------
const int      SHIFT_PERCENT  = 95;   // régime (en %) à partir duquel on demande de passer le rapport
const uint32_t SHIFT_BLINK_MS = 60;   // période du clignotement « shift »

int      rpmPercent    = 0;           // régime moteur en % du régime max
bool     shiftBlinkOn  = false;
uint32_t shiftBlinkAt  = 0;

void drawAllRings() {
  if (rpmPercent >= SHIFT_PERCENT) {
    // Alerte de passage de rapport : tous les anneaux clignotent en rouge
    uint32_t c = shiftBlinkOn ? rings.Color(255, 0, 0) : rings.Color(0, 0, 0);
    for (uint16_t i = 0; i < LEDS_PER_RING * RING_COUNT; i++) rings.setPixelColor(i, c);
  } else {
    for (uint8_t r = 0; r < RING_COUNT; r++) drawRing(r, encoders[r].level);
  }
  rings.show();
}

// Petit flash blanc sur un anneau (confirmation du clic)
void flashRing(uint8_t ring) {
  uint16_t first = ring * LEDS_PER_RING;
  for (uint8_t i = 0; i < LEDS_PER_RING; i++) rings.setPixelColor(first + i, rings.Color(255, 255, 255));
  rings.show();
  delay(80);
  drawAllRings();
}

// ---------------------------------------------------------------------------
// Setup
// ---------------------------------------------------------------------------
void setup() {
  Serial.begin(115200);
  delay(200);
  Serial.println();
  Serial.println("=== Twelve Wheel Sim — simulation phase 2 ===");
  Serial.println("Tourne les encodeurs, clique dessus, appuie sur les boutons, bouge les curseurs.");

  for (uint8_t i = 0; i < RING_COUNT; i++) {
    Encoder &e = encoders[i];
    pinMode(e.pinA, INPUT_PULLUP);
    pinMode(e.pinB, INPUT_PULLUP);
    pinMode(e.pinSw, INPUT_PULLUP);
    e.lastState = (digitalRead(e.pinA) << 1) | digitalRead(e.pinB);
  }
  attachInterrupt(digitalPinToInterrupt(encoders[0].pinA), isrEnc0, CHANGE);
  attachInterrupt(digitalPinToInterrupt(encoders[0].pinB), isrEnc0, CHANGE);
  attachInterrupt(digitalPinToInterrupt(encoders[1].pinA), isrEnc1, CHANGE);
  attachInterrupt(digitalPinToInterrupt(encoders[1].pinB), isrEnc1, CHANGE);
  attachInterrupt(digitalPinToInterrupt(encoders[2].pinA), isrEnc2, CHANGE);
  attachInterrupt(digitalPinToInterrupt(encoders[2].pinB), isrEnc2, CHANGE);

  for (uint8_t i = 0; i < BUTTON_COUNT; i++) pinMode(buttons[i].pin, INPUT_PULLUP);

  analogReadResolution(12);

  rings.begin();
  rings.setBrightness(LED_BRIGHTNESS);
  drawAllRings();

  for (uint8_t i = 0; i < RING_COUNT; i++) {
    Serial.printf("%s = %d\n", encoders[i].name, encoders[i].level);
  }
  Serial.println("Commandes série : tape HELP puis Entrée.");
}

// ---------------------------------------------------------------------------
// Boucle
// ---------------------------------------------------------------------------
void handleEncoders() {
  bool changed = false;
  for (uint8_t i = 0; i < RING_COUNT; i++) {
    Encoder &e = encoders[i];

    // Rotation : récupère les crans comptés par l'interruption
    noInterrupts();
    int detents = e.detents;
    e.detents = 0;
    interrupts();

    if (detents != 0) {
      int newLevel = constrain(e.level + detents, LEVEL_MIN, LEVEL_MAX);
      if (newLevel != e.level) {
        e.level = newLevel;
        changed = true;
        Serial.printf("%s = %d %s\n", e.name, e.level, detents > 0 ? "(+)" : "(-)");
      }
    }

    // Clic avec anti-rebond : remet la valeur par défaut
    bool read = digitalRead(e.pinSw);
    if (read != e.swLastRead) { e.swLastRead = read; e.swChangedAt = millis(); }
    if (millis() - e.swChangedAt > DEBOUNCE_MS && read != e.swStable) {
      e.swStable = read;
      if (!read) {
        e.level = e.defaultLevel;
        Serial.printf("Clic %s -> valeur par défaut %d\n", e.name, e.level);
        drawAllRings();
        flashRing(i);
      }
    }
  }
  if (changed) drawAllRings();
}

void handleButtons() {
  for (uint8_t i = 0; i < BUTTON_COUNT; i++) {
    Button &b = buttons[i];
    bool read = digitalRead(b.pin);
    if (read != b.lastRead) { b.lastRead = read; b.changedAt = millis(); }
    if (millis() - b.changedAt > DEBOUNCE_MS && read != b.stable) {
      b.stable = read;
      Serial.printf("Bouton %s %s\n", b.name, read ? "relâché" : "appuyé");
    }
  }
}

void handlePaddles() {
  for (uint8_t i = 0; i < PADDLE_COUNT; i++) {
    Paddle &p = paddles[i];
    int raw = analogRead(p.pin);                 // 0..4095
    int percent = map(raw, 0, 4095, 0, 100);

    if (p.isAxis) {
      if (percent <= AXIS_DEADZONE_LOW) percent = 0;
      if (percent >= AXIS_DEADZONE_HIGH) percent = 100;
      if (p.lastPercent < 0 || abs(percent - p.lastPercent) >= 2) {
        p.lastPercent = percent;
        Serial.printf("%s : %d %%\n", p.name, percent);
      }
    } else {
      if (!p.pressed && percent >= PADDLE_ON_PERCENT) {
        p.pressed = true;
        Serial.printf("%s : appuyée\n", p.name);
      } else if (p.pressed && percent <= PADDLE_OFF_PERCENT) {
        p.pressed = false;
        Serial.printf("%s : relâchée\n", p.name);
      }
    }
  }
}

// ---------------------------------------------------------------------------
// Commandes série
//   Format : NOM=VALEUR, une commande par ligne (insensible à la casse)
//   MGU=1..12  ERS=1..12  MIX=1..12   -> valeur envoyée par le jeu, l'anneau la suit
//   RPM=0..100                        -> régime en % ; >= 95 : les anneaux clignotent (shift)
//   BRIGHT=0..255                     -> luminosité des LED
//   STATUS                            -> affiche l'état complet
//   HELP                              -> affiche l'aide
//   Ce format pourra être envoyé tel quel par le plugin « Custom serial devices » de SimHub.
// ---------------------------------------------------------------------------
char    cmdBuffer[40];
uint8_t cmdLength = 0;

void printHelp() {
  Serial.println("--- Commandes ---");
  Serial.println("MGU=1..12 | ERS=1..12 | MIX=1..12 : valeur du jeu, l'anneau suit");
  Serial.println("RPM=0..100 : régime en %, clignotement rouge à partir de 95");
  Serial.println("BRIGHT=0..255 : luminosité des LED");
  Serial.println("STATUS : état complet | HELP : cette aide");
}

void printStatus() {
  Serial.println("--- État ---");
  for (uint8_t i = 0; i < RING_COUNT; i++) Serial.printf("%s = %d\n", encoders[i].name, encoders[i].level);
  Serial.printf("RPM = %d %%%s\n", rpmPercent, rpmPercent >= SHIFT_PERCENT ? " (SHIFT !)" : "");
  for (uint8_t i = 0; i < PADDLE_COUNT; i++) {
    if (paddles[i].isAxis) Serial.printf("%s : %d %%\n", paddles[i].name, max(paddles[i].lastPercent, 0));
    else Serial.printf("%s : %s\n", paddles[i].name, paddles[i].pressed ? "appuyée" : "relâchée");
  }
}

void processCommand(char *cmd) {
  // Mise en majuscules et suppression des espaces
  uint8_t w = 0;
  for (uint8_t r = 0; cmd[r]; r++) if (cmd[r] != ' ') cmd[w++] = toupper(cmd[r]);
  cmd[w] = 0;
  if (w == 0) return;

  if (strcmp(cmd, "HELP") == 0) { printHelp(); return; }
  if (strcmp(cmd, "STATUS") == 0) { printStatus(); return; }

  char *eq = strchr(cmd, '=');
  if (!eq || eq[1] == 0) { Serial.printf("ERR commande inconnue : %s (tape HELP)\n", cmd); return; }
  *eq = 0;
  const char *name = cmd;
  int value = atoi(eq + 1);

  for (uint8_t i = 0; i < RING_COUNT; i++) {
    if (strcmp(name, encoders[i].name) == 0) {
      if (value < LEVEL_MIN || value > LEVEL_MAX) { Serial.printf("ERR %s doit être entre %d et %d\n", name, LEVEL_MIN, LEVEL_MAX); return; }
      encoders[i].level = value;
      drawAllRings();
      Serial.printf("OK %s=%d (jeu)\n", name, value);
      return;
    }
  }
  if (strcmp(name, "RPM") == 0) {
    if (value < 0 || value > 100) { Serial.println("ERR RPM doit être entre 0 et 100"); return; }
    bool wasShift = rpmPercent >= SHIFT_PERCENT;
    rpmPercent = value;
    if (rpmPercent >= SHIFT_PERCENT && !wasShift) Serial.println("SHIFT !");
    shiftBlinkOn = true;
    shiftBlinkAt = millis();
    drawAllRings();
    Serial.printf("OK RPM=%d\n", value);
    return;
  }
  if (strcmp(name, "BRIGHT") == 0) {
    if (value < 0 || value > 255) { Serial.println("ERR BRIGHT doit être entre 0 et 255"); return; }
    rings.setBrightness(value);
    drawAllRings();
    Serial.printf("OK BRIGHT=%d\n", value);
    return;
  }
  Serial.printf("ERR paramètre inconnu : %s (tape HELP)\n", name);
}

void handleSerial() {
  while (Serial.available()) {
    char c = Serial.read();
    if (c == '\n' || c == '\r') {
      cmdBuffer[cmdLength] = 0;
      processCommand(cmdBuffer);
      cmdLength = 0;
    } else if (cmdLength < sizeof(cmdBuffer) - 1) {
      cmdBuffer[cmdLength++] = c;
    }
  }
}

void handleShiftBlink() {
  if (rpmPercent < SHIFT_PERCENT) return;
  if (millis() - shiftBlinkAt >= SHIFT_BLINK_MS) {
    shiftBlinkAt = millis();
    shiftBlinkOn = !shiftBlinkOn;
    drawAllRings();
  }
}

void loop() {
  handleSerial();
  handleEncoders();
  handleButtons();
  handlePaddles();
  handleShiftBlink();
  delay(2);
}
