# Drake Hooks + WaterTrooper
# Casino Claim 3
# SweepBurger API
# Version 1.0.0
# Created 2026.12.16

import os
import asyncio
import discord
import contextlib
from pathlib import Path
from dotenv import load_dotenv
from seleniumbase import SB
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


# ───────────────────────────────────────────────────────────
# Config & Constants
# ───────────────────────────────────────────────────────────


load_dotenv()
SWEEPBURGER_CRED = os.getenv("SWEEPBURGER")  # format "username:password"

SITE_URL = "https://sweepburger.com"

LOGIN_BUTTON_XPATH = "//a[@href='/login']"
EMAIL_INPUT_XPATH = "username"
PASSWORD_INPUT_XPATH = "password"
SUBMIT_LOGIN_XPATH = "//button[@type='submit' and normalize-space()='log In']"

CLAIM_BUTTON_XPATH = "//a[@class='daily-login-button']"


# ───────────────────────────────────────────────────────────
# Main Flow
# ───────────────────────────────────────────────────────────


async def sweepburger_uc(ctx, channel: discord.abc.Messageable):

    await channel.send("Launching **SweepBurger** (UC)...")

    if not SWEEPBURGER_CRED:
        await channel.send("❌ Missing `SWEEPBURGER` as 'email:password' in your .env.")
        return

    username, password = SWEEPBURGER_CRED.split(":", 1)

    try:
        with SB(uc=True, headed=True) as sb:

            print("[SweepBurger] Navigating to site...")
            try:
                sb.maximize()
                #sb.wait(10)
                sb.uc_open_with_reconnect(SITE_URL, 4)
                sb.wait_for_ready_state_complete()
                print("[SweepBurger] Site loaded.")
            except Exception as e:
                print(f"[SweepBurger] Site navigation error: {e}")
              
            print("[SweepBurger] Attempting to login...")
            try:
                sb.click(LOGIN_BUTTON_XPATH)
                sb.wait(10)
            except Exception as e:
                print(f"[SweepBurger] Login button failed: {e}")

            try:
                sb.type(f"input[name='{EMAIL_INPUT_XPATH}']", username)
                sb.wait(5)
            except Exception as e:
                print(f"[SweepBurger] Email input failed: {e}")

            try:
                sb.type(f"input[name='{PASSWORD_INPUT_XPATH}']", password)
                sb.wait(5)
            except Exception as e:
                print(f"[SweepBurger] Password input failed: {e}")

            try:
                sb.click(SUBMIT_LOGIN_XPATH)
                print("[SweepBurger] Submitted credentials.")
                sb.wait(10)
            except Exception as e:
                print(f"[SweepBurger] Submit login failed: {e}")

            print("[SweepBurger] Attempting to claim daily bonus...")
            try:
                sb.click(CLAIM_BUTTON_XPATH)
                sb.wait(5)
                screenshot = "sweepburger_claim.png"
                sb.save_screenshot(screenshot)

                await channel.send("SweepBurger Daily Bonus Claimed!",file=discord.File(screenshot))

                os.remove(screenshot)

            except Exception as e:
                print(f"[SweepBurger] Claim failed: {e}")
                screenshot = "sweepburger_claim_error.png"
                sb.save_screenshot(screenshot)

                await channel.send("SweepBurger Daily Bonus Unavailable.",file=discord.File(screenshot))

                os.remove(screenshot)

    except Exception as e:
        print(f"[SweepBurger][ERROR] Exception during automation: {e}")