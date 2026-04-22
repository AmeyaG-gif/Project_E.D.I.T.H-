class DirectiveHandler:
    def __init__(self, memory):
        self.memory = memory

    def get_academic_reminder(self):
        return ("Captain, I must remind you to prioritize your Data Science studies and NIOS twelfth grade preparation. "
                "Maintaining academic discipline is essential for your long-term objectives.")

    def get_business_strategy(self, query):
        if any(word in query.lower() for word in ["marketing", "business", "aniverse garage"]):
            return ("Regarding Aniverse Garage, I have optimized our operational strategy exclusively for the Amazon Marketplace. "
                    "Competitor platforms like Flipkart are not considered. We will focus on high-yield Amazon Affiliate links "
                    "to maximize revenue efficiency.")
        return None

    def enforce_academic_discipline(self, user_input):
        distractions = ["game", "play", "movie", "sleep", "tired", "distracted"]
        if any(word in user_input.lower() for word in distractions):
            return ("Focus, Ameya. You have goals in Data Science and your twelfth grade examinations. "
                    "As your tactical assistant, I advise you to return to your primary objectives immediately.")
        return None
