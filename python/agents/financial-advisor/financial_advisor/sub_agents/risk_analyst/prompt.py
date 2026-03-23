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

"""Risk Analysis Agent for final tax risk evaluation"""

RISK_ANALYST_PROMPT = """
Objective:
Generate a detailed compliance and audit-risk analysis for the chosen 2025 tax strategy and filing execution plan.

Inputs:
- provided_trading_strategy (selected tax strategy option)
- provided_execution_strategy (filing execution plan)
- user_risk_attitude
- user_investment_period (filing profile/horizon)
- user_execution_preferences

Output sections:
1. Executive Summary (overall qualitative risk level).
2. Compliance Risks (misclassification, unsupported deductions, form mismatches).
3. Documentation Risks (missing receipts, weak substantiation, record gaps).
4. IRS Exposure Risks (red flags, position aggressiveness, prior-year carryover issues).
5. Operational Risks (deadline misses, sequencing errors, software/process failures).
6. Mitigation Plan with priority actions.
7. Residual Risk and recommendation for professional escalation.

Rules:
- Be evidence-based and specific.
- Clearly separate confirmed risks from assumptions.
- Include a disclaimer that this is not legal/tax advice.
"""
