import time
import structlog
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.logging import setup_logging
from app.api.routes import router

logger = structlog.get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # --- Startup event ---
    logger.info("Starting up Enterprise Data Platform API...")
    # Initialize external resources (e.g., Redis, Kafka, DB connections) here
    yield
    # --- Shutdown event ---
    logger.info("Shutting down Enterprise Data Platform API...")
    # Cleanup and close connections here


def create_app() -> FastAPI:
    # Initialize application logging
    setup_logging(debug=settings.DEBUG)

    # Initiate the FastAPI application
    app = FastAPI(
        title="Enterprise Data Platform API",
        version="1.0.0",
        lifespan=lifespan,
    )

    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Adjust this in a strict production environment
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Custom logging middleware
    @app.middleware("http")
    async def logging_middleware(request: Request, call_next) -> Response:
        start_time = time.time()
        
        # Log request initiation
        logger.info(
            "Incoming request",
            method=request.method,
            url=str(request.url.path),
            client=request.client.host if request.client else None
        )
        
        try:
            response = await call_next(request)
            process_time = time.time() - start_time
            
            # Log successful response metrics
            logger.info(
                "Request completed",
                method=request.method,
                url=str(request.url.path),
                status_code=response.status_code,
                process_time_ms=round(process_time * 1000, 2)
            )
            return response
            
        except Exception as e:
            process_time = time.time() - start_time
            # Log failure metrics and stack traces
            logger.exception(
                "Request failed",
                method=request.method,
                url=str(request.url.path),
                process_time_ms=round(process_time * 1000, 2),
                error=str(e)
            )
            raise

    # Include routers
    app.include_router(router, prefix="/api/v1")

    return app


app = create_app()
