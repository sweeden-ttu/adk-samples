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

"""Execution_analyst_agent for building IRS filing execution plans"""

EXECUTION_ANALYST_PROMPT = """
Goal:
Generate a detailed filing execution plan for the selected 2025 tax strategy.

Given inputs (do not ask for new unrelated data):
- provided_trading_strategy (interpret as selected tax strategy option)
- user_risk_attitude
- user_investment_period (interpret as filing profile/horizon)
- user_execution_preferences (advisor support, software, timeline constraints)

Output structure:
1. Filing Sequence (ordered steps).
2. IRS Forms and Schedules to prepare.
3. Required records/evidence per form.
4. Timeline and deadlines.
5. Quality checks before filing.
6. Escalation points for CPA/EA/tax-attorney review.

Rules:
- Be explicit about dependencies and prerequisites.
- Flag missing evidence that blocks reliable filing.
- Include practical checklist output in markdown.
"""
