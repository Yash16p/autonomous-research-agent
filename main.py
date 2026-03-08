"""
Main entry point for Autonomous Research Assistant
"""
import sys
import argparse
from utils.logger import log


def start_backend():
    """Start FastAPI backend server"""
    import uvicorn
    from config.settings import settings
    
    log.info("Starting backend server...")
    uvicorn.run(
        "backend.main:app",
        host=settings.backend_host,
        port=settings.backend_port,
        reload=settings.debug
    )


def start_frontend():
    """Start Streamlit frontend"""
    import subprocess
    from config.settings import settings
    
    log.info("Starting frontend...")
    subprocess.run([
        "streamlit",
        "run",
        "app/streamlit_app.py",
        "--server.port",
        str(settings.frontend_port)
    ])


def run_research(topic: str, mode: str = "quick"):
    """Run research from command line"""
    from crew.research_crew import research_crew
    
    log.info(f"Running research on: {topic}")
    
    if mode == "quick":
        result = research_crew.quick_research(topic)
        print("\n" + "="*80)
        print("RESEARCH RESULTS")
        print("="*80)
        print(result)
    else:
        result = research_crew.conduct_research(topic)
        print("\n" + "="*80)
        print("RESEARCH RESULTS")
        print("="*80)
        print(result.get('report', 'No report generated'))


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description="Autonomous Research Assistant")
    
    parser.add_argument(
        "command",
        choices=["backend", "frontend", "research"],
        help="Command to run"
    )
    
    parser.add_argument(
        "--topic",
        type=str,
        help="Research topic (for research command)"
    )
    
    parser.add_argument(
        "--mode",
        type=str,
        choices=["quick", "full"],
        default="quick",
        help="Research mode (quick or full)"
    )
    
    args = parser.parse_args()
    
    try:
        if args.command == "backend":
            start_backend()
        
        elif args.command == "frontend":
            start_frontend()
        
        elif args.command == "research":
            if not args.topic:
                print("Error: --topic is required for research command")
                sys.exit(1)
            run_research(args.topic, args.mode)
        
    except KeyboardInterrupt:
        log.info("Shutting down...")
        sys.exit(0)
    except Exception as e:
        log.error(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
