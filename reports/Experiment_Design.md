# Experiment Design Document – Salon Initiative

## 1. Business question
Does the proposed salon initiative improve client retention without harming revenue quality, attendance, service quality or operating capacity?

## 2. Hypothesis
Primary outcome: [choose and define one metric, e.g. 90-day retention among eligible identifiable clients].
- H0: treatment and control have equal primary-outcome rates.
- H1: treatment and control differ (or treatment is higher, if a directional test is pre-specified).

## 3. Population and assignment
- Eligibility: [define eligible clients/outlets and exclusions before randomisation].
- Randomisation unit: [client or outlet/region; match delivery mechanism].
- Treatment: [precise intervention].
- Control: business as usual.
- Allocation: [e.g. 1:1], stratified by outlet and baseline activity where appropriate.
- Analysis: intention-to-treat.

## 4. Outcomes
- Primary: [one metric, numerator, denominator, observation window].
- Secondary: revenue per completed visit; no-show rate; visit frequency.
- Guardrails: refunds/complaints, discount cost, contribution margin, wait time, stylist workload and service quality.

## 5. Power and duration
Record baseline rate/mean, minimum detectable effect, alpha (typically 0.05), power (typically 80% or 90%), allocation ratio, attrition allowance, cluster size/ICC if applicable, eligible recruitment per week, recruitment duration and outcome maturation window. Attach the calculation from notebook 03.

## 6. Data quality and analysis plan
Specify client identity rules, walk-in treatment, cancellation/no-show definitions, service-name mapping, missing-data handling, duplicate handling, outlier rules and pre-treatment covariates. Check sample-ratio mismatch and baseline balance before outcome analysis.

## 7. Estimation and inference
Report intention-to-treat effect, 95% confidence interval, p-value, absolute and relative effects where useful. Use cluster-aware standard errors if randomisation is clustered. Bootstrap at the randomisation unit when appropriate.

## 8. Decision rule
GO if the primary effect meets the pre-agreed practical threshold and guardrails remain acceptable; NO-GO if evidence indicates unacceptable harm or futility; EXTEND if the interval remains too wide and additional data can resolve uncertainty. Do not decide solely from a p-value.

## 9. Risks and assumptions
Document contamination, non-compliance, attrition, identity resolution, spillovers, concurrent campaigns, seasonality, interference, measurement changes and external shocks.
