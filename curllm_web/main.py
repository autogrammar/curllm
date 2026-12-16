"""Main entry point for curllm_web"""

import sys


def main() -> int:
    """Load server dependencies only for commands that use them."""
    command = sys.argv[1].lower() if len(sys.argv) > 1 else "start"
    if command in ("--help", "-h", "help"):
        print("curllm-web - Web interface for curllm")
        print()
        print("Usage:")
        print("  curllm-web              Start server (default)")
        print("  curllm-web start        Start server")
        print("  curllm-web stop         Stop server")
        print("  curllm-web restart      Restart server")
        print("  curllm-web status       Show server status")
        print("  curllm-web --help       Show this help")
        print()
        print("Environment variables:")
        print("  CURLLM_WEB_PORT        Server port (default: 5000)")
        print("  CURLLM_WEB_HOST        Server host (default: 0.0.0.0)")
        print("  CURLLM_API_HOST        API server URL (default: http://localhost:8000)")
        print("  CURLLM_DEBUG           Enable debug mode (default: false)")
        return 0
    if command not in ("start", "stop", "restart", "status"):
        print(f"❌ Unknown command: {command}")
        print("   Use 'curllm-web --help' for usage")
        return 1

    from curllm_web.server import server_manager

    return {
        "start": server_manager.start_server,
        "stop": server_manager.stop_server,
        "restart": server_manager.restart_server,
        "status": server_manager.show_status,
    }[command]()


if __name__ == "__main__":
    sys.exit(main())
