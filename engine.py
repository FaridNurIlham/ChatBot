class EcoEngine:

    def __init__(self):

        # =====================================
        # DAILY ECO CHALLENGE
        # =====================================
        self.challenge_questions = [
            {
                "question": "🌱 Apakah Anda membawa tumbler hari ini? (ya/tidak)",
                "point": 10
            },
            {
                "question": "💡 Apakah Anda mematikan lampu saat tidak digunakan? (ya/tidak)",
                "point": 10
            },
            {
                "question": "🗑️ Apakah Anda membuang sampah pada tempatnya? (ya/tidak)",
                "point": 10
            }
        ]

        # =====================================
        # KUIS LINGKUNGAN
        # =====================================
        self.quiz_questions = [
            {
                "question":
                "♻️ Sampah plastik termasuk?\n\nA. Organik\nB. Anorganik",
                "answer": "b"
            },
            {
                "question":
                "🌳 Fungsi utama pohon adalah?\n\nA. Menyerap CO₂\nB. Menambah polusi",
                "answer": "a"
            },
            {
                "question":
                "💧 Menghemat air bertujuan untuk?\n\nA. Memboroskan air\nB. Menjaga ketersediaan air",
                "answer": "b"
            }
        ]

        # =====================================
        # ACTION TRACKER
        # =====================================
        self.actions = {
            "1": {
                "name": "🌳 Menanam Pohon",
                "point": 20
            },
            "2": {
                "name": "🥤 Membawa Tumbler",
                "point": 10
            },
            "3": {
                "name": "🚴 Naik Sepeda",
                "point": 15
            },
            "4": {
                "name": "♻️ Daur Ulang Sampah",
                "point": 20
            }
        }

        # =====================================
        # MISI HARIAN
        # =====================================
        self.missions = [
            "🥤 Membawa tumbler",
            "♻️ Memilah sampah",
            "💡 Menghemat listrik"
        ]

        self.mission_bonus = 30

        # =====================================
        # ECO SIMULATOR
        # =====================================
        self.simulator_events = [
            {
                "question":
                "🏫 Anda akan pergi ke kampus.\n\n"
                "1. Motor\n"
                "2. Sepeda\n"
                "3. Jalan Kaki",

                "best_answer": "3",
                "point": 20
            },
            {
                "question":
                "🍱 Saat makan siang.\n\n"
                "1. Plastik sekali pakai\n"
                "2. Wadah sendiri",

                "best_answer": "2",
                "point": 20
            },
            {
                "question":
                "💡 Saat meninggalkan ruangan.\n\n"
                "1. Lampu tetap menyala\n"
                "2. Matikan lampu",

                "best_answer": "2",
                "point": 20
            }
        ]

        # =====================================
        # CARBON CALCULATOR
        # kg CO2 per km (estimasi sederhana)
        # =====================================
        self.carbon_data = {
            "motor": 0.09,
            "mobil": 0.20,
            "bus": 0.05,
            "kereta": 0.04,
            "sepeda": 0.00
        }

        # =====================================
        # ECO TIPS
        # =====================================
        self.tips = {

            "menghemat listrik": [
                "Matikan lampu saat siang hari.",
                "Cabut charger yang tidak digunakan.",
                "Gunakan lampu LED hemat energi.",
                "Matikan perangkat sebelum tidur."
            ],

            "mencegah banjir": [
                "Jangan membuang sampah sembarangan.",
                "Bersihkan selokan secara rutin.",
                "Perbanyak area resapan air.",
                "Menanam pohon di sekitar rumah."
            ],

            "mengurangi sampah plastik": [
                "Gunakan tumbler.",
                "Bawa tas belanja sendiri.",
                "Kurangi plastik sekali pakai.",
                "Pilih produk yang dapat didaur ulang."
            ],

            "hemat air": [
                "Matikan keran saat tidak digunakan.",
                "Perbaiki kebocoran air.",
                "Gunakan air secukupnya.",
                "Tampung air hujan untuk menyiram tanaman."
            ]
        }

    # =====================================
    # BADGE
    # =====================================
    def get_badge(self, score):

        if score >= 150:
            return "👑 Eco Legend"

        elif score >= 100:
            return "🌟 Eco Hero"

        elif score >= 60:
            return "🌱 Green Warrior"

        return "🍃 Eco Beginner"

    # =====================================
    # LEVEL
    # =====================================
    def get_level(self, score):

        if score >= 150:
            return 5

        elif score >= 120:
            return 4

        elif score >= 80:
            return 3

        elif score >= 40:
            return 2

        return 1

    # =====================================
    # PROGRESS
    # =====================================
    def get_progress(self, score):

        progress = score / 150

        if progress > 1:
            progress = 1

        return progress

    # =====================================
    # ACTION MENU
    # =====================================
    def get_action_menu(self):

        return (
            "🌳 Eco Action Tracker\n\n"
            "1. Menanam Pohon\n"
            "2. Membawa Tumbler\n"
            "3. Naik Sepeda\n"
            "4. Daur Ulang Sampah\n\n"
            "Pilih angka 1-4"
        )

    # =====================================
    # MISI
    # =====================================
    def get_mission_text(self):

        text = "🎯 Misi Harian\n\n"

        for mission in self.missions:
            text += f"✅ {mission}\n"

        text += (
            f"\nBonus Penyelesaian: "
            f"+{self.mission_bonus} poin"
        )

        return text

    # =====================================
    # SUMMARY
    # =====================================
    def get_summary(self, score):

        badge = self.get_badge(score)
        level = self.get_level(score)

        return (
            f"🏆 Skor : {score}\n\n"
            f"⭐ Level : {level}\n"
            f"🎖️ Badge : {badge}"
        )

    # =====================================
    # CARBON CALCULATOR
    # =====================================
    def calculate_carbon(self, vehicle, distance):

        vehicle = vehicle.lower()

        if vehicle not in self.carbon_data:
            return None

        return self.carbon_data[vehicle] * distance

    # =====================================
    # TIPS
    # =====================================
    def get_tips(self, keyword):

        keyword = keyword.lower()

        if keyword in self.tips:

            result = f"💡 Tips {keyword.title()}\n\n"

            for tip in self.tips[keyword]:
                result += f"• {tip}\n"

            return result

        return (
            "Topik tidak ditemukan.\n\n"
            "Coba:\n"
            "- menghemat listrik\n"
            "- mencegah banjir\n"
            "- mengurangi sampah plastik\n"
            "- hemat air"
        )