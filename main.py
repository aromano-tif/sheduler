"""ONE-TIME SETUP: create the scheduled deployment (Fridays 16:00 Europe/Rome).

Created from code rather than a deployments/*.md file because the repo mount needs
the GitHub token, which must not sit in a committed file. Run once; put the printed
ID in .env as DEPLOYMENT_ID. Running it again creates a SECOND deployment.
"""
import os

import anthropic

from common import REPO_URL, agent_id, env_id, vault_id

client = anthropic.Anthropic()