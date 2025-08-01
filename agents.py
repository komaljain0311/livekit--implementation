from pathlib import Path
import logging
from dotenv import load_dotenv
from llama_index.core import (
    SimpleDirectoryReader,
    StorageContext,
    VectorStoreIndex,
    load_index_from_storage,
)
from livekit import agents
from livekit.agents import AgentSession, Agent, RoomInputOptions, AutoSubscribe, llm
from livekit.plugins import (
    openai,
    deepgram,
    silero,
    noise_cancellation
)

from prompts import SESSION_INSTRUCTION, AGENT_INSTRUCTION

# Initialize logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("voice_rag_agent")

load_dotenv()

# RAG Setup - check if storage already exists
THIS_DIR = Path(__file__).parent
PERSIST_DIR = THIS_DIR / "query-engine-storage"

if not PERSIST_DIR.exists():
    logger.info("📁 No persisted index found, building new index from data files...")
    # load the documents and create the index
    documents = SimpleDirectoryReader(THIS_DIR / "data").load_data()
    logger.info(f"📄 Loaded {len(documents)} documents.")
    index = VectorStoreIndex.from_documents(documents)
    # store it for later
    index.storage_context.persist(persist_dir=PERSIST_DIR)
    logger.info("✅ Index built and persisted.")
else:
    logger.info("📂 Loading index from storage...")
    # load the existing index
    storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
    index = load_index_from_storage(storage_context)
    logger.info("✅ Index loaded from storage.")

@llm.function_tool
async def query_info(query: str) -> str:
    """Get more information about Cogent Infotech Corporation services and policies"""
    logger.info(f"🔍 RAG function tool called with query: '{query}'")
    query_engine = index.as_query_engine(use_async=True)
    res = await query_engine.aquery(query)
    
    if not res.source_nodes:
        logger.warning("⚠️ No source documents were used in the response.")
    else:
        logger.info(f"✅ Used {len(res.source_nodes)} source documents.")
        for node in res.source_nodes:
            logger.debug(f"📚 Source content preview: {node.node.text[:100]}...")
    
    logger.info(f"🧠 Query result: {res.response}")
    return str(res.response)

class Assistant(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=AGENT_INSTRUCTION,
            vad=silero.VAD.load(),
            stt=deepgram.STT(),
            llm=openai.realtime.RealtimeModel(voice="ash"),
            tts=openai.TTS(),
            tools=[query_info]  # Add RAG tool
        )

async def entrypoint(ctx: agents.JobContext):
    await ctx.connect(auto_subscribe=AutoSubscribe.AUDIO_ONLY)
    logger.info("🔗 Connected to LiveKit room.")
    
    session = AgentSession()
    
    await session.start(
        room=ctx.room,
        agent=Assistant(),
        room_input_options=RoomInputOptions(
            # LiveKit Cloud enhanced noise cancellation
            # - If self-hosting, omit this parameter
            # - For telephony applications, use `BVCTelephony` for best results
            noise_cancellation=noise_cancellation.BVC(),
        ),
    )

    logger.info("🎤 Voice agent session started.")
    await session.say(SESSION_INSTRUCTION, allow_interruptions=True)

if __name__ == "__main__":
    logger.info("🚀 Launching RAG voice agent with LiveKit...")
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))