class MockLLM(LLMProvider):

    async def generate(self, history, text: str) -> str:

        text = text.lower()

        # ROLE NAME
        if "role name" in text or "what is the role" in text:
            return "The role name is AI Internship – Voice Agent Development."

        # ROLE OVERVIEW
        if "role overview" in text or "tell me about the role" in text:
            return (
                "This AI Internship focuses on building and improving real-time voice agents. "
                "Interns will work on Large Language Model integration, WebSocket communication, "
                "and optimizing conversational AI workflows."
            )

        # EXPERIENCE EXPECTED
        if "experience" in text or "skills" in text:
            return (
                "We expect candidates to have basic Python programming knowledge, "
                "understanding of AI concepts, familiarity with APIs, "
                "and strong interest in real-time AI systems."
            )

        # COMPANY INTRODUCTION
        if "company" in text:
            return (
                "XYZ Company builds scalable voice-based AI systems "
                "designed for real-time conversational applications."
            )

        # TECHNOLOGIES USED
        if "technology" in text or "tech stack" in text:
            return (
                "The main technologies used include Python, FastAPI, "
                "WebSockets, and Large Language Model integration."
            )

        # INTERVIEW PROCESS
        if "interview process" in text:
            return (
                "The interview process includes a discussion of your projects, "
                "a technical evaluation, and a conversation about your approach to problem-solving."
            )
        
         # PROJECT RELATED
        if "voice agent" in text:
            return (
                "The voice agent supports two phases: "
                "a pre-recorded introduction phase and a live AI interaction phase."
            )
        
        if "learning opportunity" in text:
            return (
                "Interns will gain hands-on experience with real-time AI systems "
                "and scalable backend design."
            )

        # DEFAULT RESPONSE
        return (
            "Nice question! This assistant is currently focused on the AI Internship overview. "
            "For more detailed information, please connect with the HR team. Thank you."
        )