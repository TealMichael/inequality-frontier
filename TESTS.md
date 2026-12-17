# Version 1.1 verification

- Generated 5,000 expeditions (105,000 questions). Checked the three 7-question skill sets, all four operators per skill, signed values, zero, decimals, writing vocabulary, membership of each candidate, endpoint inclusion, direction, and alignment of boundaries and test values to nine ticks. Reviewed the templates for single-variable comparisons only.
- Tested the three unlock thresholds for each of four systems for changes to both ship artwork and flight outcomes. Checked route eligibility and remaining resources across 20,000 randomized ship and mission states. All four operators were evaluated. Every tested state had a viable fallback.
- Ran 20 full expeditions per engine in headless Chromium 149 and WebKit 26.5 with accelerated flight callbacks. Tested first tries, retries, repeated scoring calls, equivalent decimals, allocation, locked routes, suggested routes, fuel, hull, XP, log counts, end state and reload. Zero-point runs finished and perfect runs earned exactly 84. No JavaScript errors in those runs.
- Checked touch targets and endpoint placement at 768×1024, 1024×768, 744×1133, 1180×820 and 667×960. Tested reload after a miss, during a reduced-motion leg and at the end. Tested the blocked-storage warning and start flow.
- Local Streamlit smoke test in both engines included a page reload and normal-speed two-leg Launch Day, approximately 25 seconds. Physical Safari, school device policies, hosting and school Wi-Fi remain unverified.

## Controlled XP comparison

Each run earned the same number of points in every mission, chose suggested routes and used the lower of the two possible mission yield modifiers. Specialist runs put all points in one system.

| Math | Balanced | Engines | Shields | Sensors | Energy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0/84 | 322 | 322 | 322 | 322 | 322 |
| 42/84 | 654 | 669 | 690 | 690 | 679 |
| 63/84 | 871 | 841 | 851 | 858 | 844 |
| 84/84 | 1070 | 998 | 993 | 1011 | 994 |

The automated comparison used controlled inputs. Actual classroom scores vary with decisions and mission yield.
