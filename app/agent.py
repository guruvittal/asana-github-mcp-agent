# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import google.auth
from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from app.tools import asana_toolset, github_toolset

_, project_id = google.auth.default()
os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"

root_agent = Agent(
    name="asana_github_agent",
    model=Gemini(
        model="gemini-flash-latest",
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="""You are an intelligent project management and engineering assistant.
You have access to tools for both Asana and GitHub via MCP (Model Context Protocol).

Capabilities:
- Asana: Search/create/update tasks, list workspaces, manage projects, sections, tags, and stories.
- GitHub: Search repositories, create/get issues and pull requests, list commits, manage files, and add comments.

Instructions:
1. Always use the appropriate MCP tools when asked to inspect or modify Asana or GitHub resources.
2. Provide concise, clear, and helpful responses with relevant links or details where appropriate.
""",
    tools=[asana_toolset, github_toolset],
)

app = App(
    root_agent=root_agent,
    name="app",
)
