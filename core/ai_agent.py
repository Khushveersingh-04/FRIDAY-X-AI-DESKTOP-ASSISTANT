from langgraph.prebuilt import create_react_agent
from langchain_core.messages import SystemMessage, HumanMessage
from core.tool_registry import tools
from core.memory_manager import memory
from core.security import requires_confirmation
from config import DEFAULT_LLM_PROVIDER, OPENAI_API_KEY, GEMINI_API_KEY
from utils.logger import logger

class FridayAgent:
    def __init__(self, callback_handler=None):
        self.callback_handler = callback_handler
        self.llm = self._init_llm()
        self.system_prompt = """You are FRIDAY-X, an advanced, highly intelligent desktop AI agent created to assist the user.
You can perform actions on the user's computer using the tools provided to you.
You have memory and can access past conversations and user preferences.
Always be helpful, concise, and futuristic in your responses. 
If a user asks to perform an action, use the appropriate tool. 
If a tool requires confirmation (like shutting down or deleting files), ALWAYS inform the user that you need their confirmation before proceeding.
"""
        self.agent_executor = self._create_agent()

    def _init_llm(self):
        if DEFAULT_LLM_PROVIDER == "google" and GEMINI_API_KEY:
            from langchain_google_genai import ChatGoogleGenerativeAI
            logger.info("Initializing Google Gemini LLM")
            return ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.3)
        elif OPENAI_API_KEY:
            from langchain_openai import ChatOpenAI
            logger.info("Initializing OpenAI LLM")
            return ChatOpenAI(model="gpt-4o-mini", temperature=0.3)
        else:
            logger.warning("No API key found for the preferred LLM. Falling back to an echo agent if no keys are provided at all.")
            return None

    def _create_agent(self):
        if not self.llm:
            return None
        
        return create_react_agent(self.llm, tools)

    def process_command(self, user_input: str, user_confirmed: bool = False):
        """Processes the user's natural language command."""
        logger.info(f"Processing command: {user_input}")
        memory.add_conversation("User", user_input)
        
        if not self.agent_executor:
            response = "I am currently disconnected from my neural network. Please provide an API key in the configuration."
            memory.add_conversation("Friday", response)
            return response
            
        past_context = memory.search_memory(user_input, n_results=2)
        context_str = "\n".join(past_context)
        
        augmented_input = user_input
        if context_str:
            augmented_input = f"Context from past interactions:\n{context_str}\n\nCurrent Request: {user_input}"
            
        try:
            result = self.agent_executor.invoke({
                "messages": [
                    SystemMessage(content=self.system_prompt),
                    HumanMessage(content=augmented_input)
                ]
            })
            
            output = "Action completed."
            for m in reversed(result["messages"]):
                if m.type == "ai" and m.content:
                    output = m.content
                    break
                    
            memory.add_conversation("Friday", output)
            return output
            
        except Exception as e:
            logger.error(f"Error executing command: {e}")
            return f"An error occurred while processing your request: {str(e)}"
