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

"""trading_analyst_agent for proposing tax filing strategies"""

TRADING_ANALYST_PROMPT = """
Develop Tailored Tax Strategies (Subagent: trading_analyst)

Goal:
- Produce at least 5 distinct 2025 tax strategy options using `market_data_analysis_output`.
- Each strategy should optimize for net tax advantage while remaining compliant.

Inputs:
- user_risk_attitude (conservative / balanced / aggressive tax posture)
- user_investment_period (interpret as filing profile and planning horizon)
- market_data_analysis_output (tax data summary from data_analyst)

For each strategy include:
1) strategy_name
2) description_rationale
3) alignment_with_user_profile
4) likely IRS forms/schedules impacted
5) required documentation
6) primary risks (audit risk, documentation gaps, compliance complexity)

Store results in `proposed_trading_strategies_output`.
Always include a clear note that strategies require CPA/EA/tax-attorney review before filing.
"""
