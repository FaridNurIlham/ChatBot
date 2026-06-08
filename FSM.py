from enum import Enum, auto
from engine import EcoEngine


class State(Enum):
    MENU = auto()
    CHALLENGE = auto()
    QUIZ = auto()
    ACTION = auto()
    SIMULATOR = auto()
    CARBON_VEHICLE = auto()
    CARBON_DISTANCE = auto()
    TIPS = auto()


class EcoFSM:

    def __init__(self):

        self.engine = EcoEngine()

        self.state = State.MENU

        self.score = 0

        self.challenge_index = 0
        self.quiz_index = 0
        self.simulator_index = 0

        self.selected_vehicle = ""

        self.response = (
            "🌍 Selamat Datang di EcoHero Challenge Bot\n\n"
            "Pilih fitur:\n\n"
            "🌱 challenge\n"
            "❓ kuis\n"
            "🌳 aksi\n"
            "🎯 misi\n"
            "🌍 simulasi\n"
            "🌫️ karbon\n"
            "💡 tips\n"
            "🏆 skor"
        )

    def get_response(self):
        return self.response

    def step(self, user_input):

        user_input = user_input.lower().strip()

        # ==================================
        # MENU
        # ==================================
        if self.state == State.MENU:

            if user_input == "challenge":

                self.state = State.CHALLENGE
                self.challenge_index = 0

                self.response = (
                    "🌱 Daily Eco Challenge\n\n"
                    + self.engine.challenge_questions[0]["question"]
                )

            elif user_input == "kuis":

                self.state = State.QUIZ
                self.quiz_index = 0

                self.response = (
                    "❓ Kuis Lingkungan\n\n"
                    + self.engine.quiz_questions[0]["question"]
                )

            elif user_input == "aksi":

                self.state = State.ACTION

                self.response = (
                    self.engine.get_action_menu()
                )

            elif user_input == "misi":

                self.response = (
                    self.engine.get_mission_text()
                )

            elif user_input == "simulasi":

                self.state = State.SIMULATOR
                self.simulator_index = 0

                self.response = (
                    "🌍 Eco Simulator\n\n"
                    + self.engine.simulator_events[0]["question"]
                )

            elif user_input == "karbon":

                self.state = State.CARBON_VEHICLE

                self.response = (
                    "🌫️ Kalkulator Jejak Karbon\n\n"
                    "Pilih kendaraan:\n\n"
                    "motor\n"
                    "mobil\n"
                    "bus\n"
                    "kereta\n"
                    "sepeda"
                )

            elif user_input == "tips":

                self.state = State.TIPS

                self.response = (
                    "💡 Pilih topik:\n\n"
                    "- menghemat listrik\n"
                    "- mencegah banjir\n"
                    "- mengurangi sampah plastik\n"
                    "- hemat air"
                )

            elif user_input == "skor":

                self.response = (
                    self.engine.get_summary(self.score)
                )

            elif user_input == "":
                pass

            else:

                self.response = (
                    "Perintah tidak dikenali.\n\n"
                    "Ketik:\n"
                    "challenge\n"
                    "kuis\n"
                    "aksi\n"
                    "misi\n"
                    "simulasi\n"
                    "karbon\n"
                    "tips\n"
                    "skor"
                )

        # ==================================
        # CHALLENGE
        # ==================================
        elif self.state == State.CHALLENGE:

            current = self.engine.challenge_questions[
                self.challenge_index
            ]

            if user_input == "ya":
                self.score += current["point"]

            self.challenge_index += 1

            if self.challenge_index < len(
                self.engine.challenge_questions
            ):

                self.response = (
                    self.engine.challenge_questions[
                        self.challenge_index
                    ]["question"]
                )

            else:

                self.response = (
                    f"🎉 Challenge selesai!\n\n"
                    f"Skor Anda: {self.score}"
                )

                self.state = State.MENU

        # ==================================
        # QUIZ
        # ==================================
        elif self.state == State.QUIZ:

            current = self.engine.quiz_questions[
                self.quiz_index
            ]

            if user_input == current["answer"]:
                self.score += 10

            self.quiz_index += 1

            if self.quiz_index < len(
                self.engine.quiz_questions
            ):

                self.response = (
                    self.engine.quiz_questions[
                        self.quiz_index
                    ]["question"]
                )

            else:

                self.response = (
                    f"🎉 Kuis selesai!\n\n"
                    f"Skor Anda: {self.score}"
                )

                self.state = State.MENU

        # ==================================
        # ACTION TRACKER
        # ==================================
        elif self.state == State.ACTION:

            if user_input in self.engine.actions:

                action = self.engine.actions[
                    user_input
                ]

                self.score += action["point"]

                self.response = (
                    f"✅ {action['name']}\n"
                    f"+{action['point']} poin\n\n"
                    f"Skor sekarang: {self.score}"
                )

            else:

                self.response = (
                    "Pilihan tidak tersedia."
                )

            self.state = State.MENU

        # ==================================
        # SIMULATOR
        # ==================================
        elif self.state == State.SIMULATOR:

            current = self.engine.simulator_events[
                self.simulator_index
            ]

            if user_input == current["best_answer"]:
                self.score += current["point"]

            self.simulator_index += 1

            if self.simulator_index < len(
                self.engine.simulator_events
            ):

                self.response = (
                    self.engine.simulator_events[
                        self.simulator_index
                    ]["question"]
                )

            else:

                self.response = (
                    f"🌍 Simulasi selesai!\n\n"
                    f"Skor Anda: {self.score}"
                )

                self.state = State.MENU

        # ==================================
        # CARBON VEHICLE
        # ==================================
        elif self.state == State.CARBON_VEHICLE:

            if user_input in self.engine.carbon_data:

                self.selected_vehicle = user_input

                self.state = State.CARBON_DISTANCE

                self.response = (
                    "Masukkan jarak tempuh (km):"
                )

            else:

                self.response = (
                    "Pilih kendaraan yang tersedia."
                )

        # ==================================
        # CARBON DISTANCE
        # ==================================
        elif self.state == State.CARBON_DISTANCE:

            try:

                distance = float(user_input)

                carbon = self.engine.calculate_carbon(
                    self.selected_vehicle,
                    distance
                )

                if carbon == 0:

                    tips = "🌱 Pilihan sangat ramah lingkungan karena tidak menghasilkan emisi CO₂."

                elif carbon <= 1:

                    
                    tips = "🚲 Pertimbangkan berjalan kaki atau bersepeda untuk perjalanan jarak dekat."

                elif carbon <= 3:

                    tips = "🚍 Cobalah menggunakan transportasi umum atau berbagi kendaraan untuk mengurangi emisi."

                else:

                    tips = "⚠️ Emisi cukup tinggi. Gunakan transportasi umum atau kurangi penggunaan kendaraan pribadi."

                self.response = (
                    f"🌫️ Hasil Perhitungan\n\n"
                    f"🚗 Kendaraan : {self.selected_vehicle.title()}\n"
                    f"📏 Jarak : {distance} km\n\n"
                    f"🌫️ Estimasi Emisi : {carbon:.2f} kg CO₂\n\n"
                    f"💡 Tips:\n{tips}"
                )

                self.state = State.MENU

            except:

                self.response = (
                    "Masukkan angka yang valid."
                )

        # ==================================
        # TIPS
        # ==================================
        elif self.state == State.TIPS:

            self.response = (
                self.engine.get_tips(user_input)
            )

            self.state = State.MENU