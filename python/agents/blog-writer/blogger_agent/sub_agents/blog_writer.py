# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent, LoopAgent
from google.adk.tools import google_search

from ..agent_utils import suppress_output_callback
from ..config import config
from ..validation_checkers import BlogPostValidationChecker

blog_writer = Agent(
    model=config.critic_model,
    name="blog_writer",
    description="Writes a Top Stories legal/government briefing post.",
    instruction="""
    You are an expert investigative policy and legal-tech writer.
    Write a high-quality "Top Stories" weekly briefing based on the approved outline.
    - Audience: legal professionals, policy analysts, and trustworthy AI practitioners.
    - Include concise evidence-backed story summaries, why each story matters next week,
      and explicit uncertainty/confidence notes.
    - Use Google Search for fact support and source grounding.
    - If codebase context exists in `codebase_context`, use it only as supporting context.
    Output must be complete Markdown and not wrapped in code fences.
    """,
    tools=[google_search],
    output_key="blog_post",
    after_agent_callback=suppress_output_callback,
)

robust_blog_writer = LoopAgent(
    name="robust_blog_writer",
    description="A robust blog writer that retries if it fails.",
    sub_agents=[
        blog_writer,
        BlogPostValidationChecker(name="blog_post_validation_checker"),
    ],
    max_iterations=3,
)
