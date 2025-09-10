from browser_use import Agent, ChatGoogle, BrowserProfile
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def run_task(task: str):
    llm = ChatGoogle(model="gemini-2.5-flash")

    # Use BrowserProfile instead of BrowserConfig
    browser_profile = BrowserProfile(
        user_data_dir="/Users/muhammedfayizkv/browser-use-profile"
    )

    agent = Agent(task=task, llm=llm, browser_profile=browser_profile)
    await agent.run()

async def main():
    while True:
        task = input("\nEnter a task (or type 'exit' to quit): ").strip()
        if task.lower() in ["exit", "quit"]:
            print("Exiting...")
            break
        await run_task(task)

if __name__ == "__main__":
    asyncio.run(main())
