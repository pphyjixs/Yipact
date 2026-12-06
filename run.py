import argparse
import asyncio
import webbrowser

import uvicorn


class ShowcaseServer(uvicorn.Server):
    async def startup(self, sockets=None):
        await super().startup(sockets=sockets)
        if self.started:
            url = f"http://{self.config.host}:{self.config.port}/"
            asyncio.get_running_loop().run_in_executor(None, webbrowser.open, url)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="译拍即合 Yipact")
    parser.add_argument("--local", action="store_true", help="启动本地服务，手动打开浏览器")
    args = parser.parse_args()
    config = uvicorn.Config("backend.main:app", host="127.0.0.1", port=8765)
    server = uvicorn.Server(config) if args.local else ShowcaseServer(config)
    server.run()
