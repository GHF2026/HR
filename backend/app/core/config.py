"""
    搴旂敤绋嬪簭閰嶇疆璁剧疆
"""
from pathlib import Path
from typing import List, Optional
from pydantic import field_validator, Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """搴旂敤绋嬪簭璁剧疆"""

    # 鍩烘湰搴旂敤璁剧疆
    PROJECT_NAME: str = "HR Agent"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # API璁剧疆
    API_V1_STR: str = "/api/v1"

    # 瀹夊叏璁剧疆
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8澶?
    # CORS璁剧疆
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8080"]

    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def assemble_cors_origins(cls, v):
        """缁勮CORS婧?""
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    # 鏁版嵁搴撹缃?    DATABASE_URL: str = "postgresql://username:password@localhost:5432/hr_agent"
    DATABASE_HOST: str = "localhost"
    DATABASE_PORT: int = 5432
    DATABASE_NAME: str = "hr_agent"
    DATABASE_USER: str = "username"
    DATABASE_PASSWORD: str = "password"
    DATABASE_POOL_SIZE: int = 10
    DATABASE_MAX_OVERFLOW: int = 20

    # 杩滅▼鏈嶅姟閰嶇疆
    HR_SERVICE_HOST: str = "127.0.0.1"
    HR_SERVICE_PORT: int = 8000
    HR_SERVICE_APIKEY: str = "your - api - key"

    @property
    def DATABASE_NAME_FROM_URL(self) -> str:
        """浠嶥ATABASE_URL涓彁鍙栨暟鎹簱鍚嶇О"""
        if "/" in self.DATABASE_URL:
            return self.DATABASE_URL.split("/")[-1]
        return self.DATABASE_NAME

    # 鍚戦噺鏁版嵁搴撹缃?    VECTOR_DIMENSION: int = 1536  # 閫氫箟鍗冮棶 text-embedding-v1缁村害


    # LLM璁剧疆
    LLM_API_KEY: Optional[str] = None
    LLM_BASE_URL: Optional[str] = None
    LLM_MODEL: str = "qwen-max"

    # 宓屽叆璁剧疆
    EMBEDDING_API_KEY: Optional[str] = None
    EMBEDDING_BASE_URL: Optional[str] = None
    EMBEDDING_MODEL: str = "text-embedding-v1"

    # Qwen璁剧疆
    QWEN_API_KEY: Optional[str] = None
    QWEN_MODEL: str = "gte-rerank-v2"  # 榛樿Qwen閲嶆帓妯″瀷

    # 鏂囦欢涓婁紶璁剧疆
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    UPLOAD_DIR: str = "uploads"

    # Dify 宸ヤ綔娴侀厤缃?    DIFY_BASE_URL: str = "http://nginx.docker.orb.local/v1"
    DIFY_API_KEY: str = ""
    DIFY_USER_ID: str = "hr-agent-user"

    # 閲嶆帓璁剧疆
    RERANK_ENABLED: bool = True  # 鍚敤閲嶆帓锛堜娇鐢≦wen妯″瀷锛?    RERANK_TOP_K: int = 10  # 闇€瑕侀噸鎺掔殑鍊欓€夐」鏁伴噺
    RERANK_FINAL_K: int = 10  # 閲嶆帓鍚庣殑鏈€缁堢粨鏋滄暟閲?
    # 鏌ヨ鏀瑰啓璁剧疆
    KB_QUERY_ENHANCE_ENABLED: bool = True  # 鍚敤鏌ヨ鏀瑰啓鍔熻兘
    KB_QUERY_EXPANSION_MAX_TERMS: int = 6  # 鏌ヨ鎵╁睍鏈€澶ф湳璇暟閲?
    # RAG 鍒嗘暟缁勫悎鏉冮噸璁剧疆
    RAG_CONTENT_WEIGHT: float = 0.7  # 鍚戦噺鐩镐技搴︽潈閲?    RAG_TEXT_WEIGHT: float = 0.3  # 鏂囨湰鍖归厤鏉冮噸
    RAG_MIN_SIMILARITY_SCORE: float = 0  # 浣庝簬璇ラ槇鍊肩殑妫€绱㈢粨鏋滃皢琚繃婊?
    # 涓婁笅鏂囪缃?    CONTEXT_LIMIT: int = Field(10, description="瑕佹绱㈢殑涓婁笅鏂囨枃妗ｆ暟閲?)  # 瑕佹绱㈢殑涓婁笅鏂囨枃妗ｆ暟閲?
    # 鏃ュ織璁剧疆
    LOG_LEVEL: str = "INFO"
    LOG_FORMAT: str = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

    # 杩滅▼鏈嶅姟璇锋眰/鍝嶅簲鏃ュ織璁剧疆
    REMOTE_SERVICE_LOG_ENABLED: bool = False  # 鏄惁杈撳嚭杩滅▼鏈嶅姟璇锋眰/鍝嶅簲璇︽儏

    model_config = {
        "env_file": Path(__file__).parent.parent.parent / ".env",  # 姝ｇ‘鐨?env鏂囦欢璺緞
        "case_sensitive": True,
        "extra": "ignore"
    }


settings = Settings()
