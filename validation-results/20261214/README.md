# PR #10752: 60 historical fork experiments

Checker pinned to `ecceb7ea433bc35f8b78d5e81ae681ace5780e6c`. Date: 2026-12-14 (Asia/Shanghai).

60 actual PRs in kangbintNV/flashinfer, using 60 distinct merged upstream PRs: 30 API diff and 30 Bot Run. All are open and unmerged. No overlap with the prior recorded experiment source set.

## Results

| Validation | Result |
| --- | --- |
| API diff, 30 native Actions runs | 5 blocking, 3 warning, 22 compatible or no API risk |
| API publication | 8 summary comments and 44 inline comments; 0 failed or unplaced |
| Bot Run, 30 native Actions runs | 21 authentic bot-reply shortcuts + 8 rule exemptions = 29 success; 1 service_error |
| Bot Run, native no-reply diagnostics | 8 GPU-required, 3 CPU-only, 10 service_error |
| Supplemental local replay, all 30 source cases | benchmark_only: 2, cpu_only: 7, docs_only: 5, gpu_required: 16 |
| Real local inference | 11 cases, 22 requests, all HTTP 200 |
| GitHub-hosted inference | 11 latest requests, all HTTP 403; native results retained |

**The API diff paths and deterministic/reply Bot Run paths were verified in Actions. GitHub-hosted LLM validation remains blocked by HTTP 403. Local inference is reported separately and did not overwrite any native status. This is not an all-green native LLM claim.**

## What was executed

The fork default branch contains an isolated experiment workflow and historical I/O adapter. Every job checks out the exact checker SHA above and verifies SHA-256 hashes of 28 checker source files. The checker decision/publication logic was not patched. API uses the production Gate.run_scan path and actual sticky/inline publication. Bot uses the production run_pr path, authentic original comments, and actual fork-head commit statuses created by github-actions[bot].

Each sample retains the original landed merge first-parent comparison. The complete base/head Git trees match the original trees except declared workflow/manifest overlays. The adapter maps independent historical base branches to main; it does not establish the upstream event resolver or branch-protection behavior. Bot replies are read as original upstream evidence, never impersonated as fork comments. A separate no-reply diagnostic prevents reply shortcuts from hiding impact-classification coverage.

Both the existing INFERENCE_API_KEY and an isolated current-credential secret were tried. The original secret was not modified. After collection, the experiment workflow was restored to the existing secret and the temporary dedicated secret was deleted. A minimal hosted request also returned 403, while the same current credential and checker request succeeded locally. The service-side cause has not been established. Earlier pilot attempts are recorded below; their results were not silently treated as passes.

Selection was stratified using static preflight to cover branches. Native/preflight agreement is a consistency check, not an independent measurement of classification accuracy. Spot checks confirmed removed module/import paths, changed defaults, decorator-removal warnings, version-only and mocked-test exemptions, and GPU-test changes. Supplemental evidence-size/context warnings remain in full artifacts/local logs. No experimental-only branch was covered.

No GPU jobs, internal bot commands, merges, branch-protection changes or upstream comments were performed. AI assistance was used to prepare and audit these experiments.

## Evidence files

- [Machine-readable summary](summary.json)
- [Every case and evidence links](results.json)
- [CSV](results.csv)
- [Immutable source/tree audit](source-audit.json)
- [Pinned checker source hashes](checker-hashes.json)
- [Refreshed fork PR state](live-pr-state.json)

Full native inputs, model requests and output evidence are attached to the Actions runs below. Full supplemental local responses are retained locally; their hashes are included in results.json.

## All 60 experiments

| Lane | Merged source PR | Fork PR | Native gate | Diagnostic / local impact | Actions |
| --- | --- | --- | --- | --- | --- |
| api | [#8900](https://github.com/flashinfer-ai/flashinfer/pull/8900) | [#280](https://github.com/kangbintNV/flashinfer/pull/280) | failure | blocking | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259068438) |
| api | [#8908](https://github.com/flashinfer-ai/flashinfer/pull/8908) | [#282](https://github.com/kangbintNV/flashinfer/pull/282) | failure | blocking | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259825357) |
| api | [#8921](https://github.com/flashinfer-ai/flashinfer/pull/8921) | [#283](https://github.com/kangbintNV/flashinfer/pull/283) | failure | blocking | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259837899) |
| api | [#8912](https://github.com/flashinfer-ai/flashinfer/pull/8912) | [#284](https://github.com/kangbintNV/flashinfer/pull/284) | failure | blocking | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259853284) |
| api | [#4965](https://github.com/flashinfer-ai/flashinfer/pull/4965) | [#285](https://github.com/kangbintNV/flashinfer/pull/285) | failure | blocking | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259874962) |
| api | [#8391](https://github.com/flashinfer-ai/flashinfer/pull/8391) | [#286](https://github.com/kangbintNV/flashinfer/pull/286) | success | warning | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259887290) |
| api | [#9438](https://github.com/flashinfer-ai/flashinfer/pull/9438) | [#287](https://github.com/kangbintNV/flashinfer/pull/287) | success | warning | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259899173) |
| api | [#3404](https://github.com/flashinfer-ai/flashinfer/pull/3404) | [#288](https://github.com/kangbintNV/flashinfer/pull/288) | success | warning | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49259979420) |
| api | [#10581](https://github.com/flashinfer-ai/flashinfer/pull/10581) | [#289](https://github.com/kangbintNV/flashinfer/pull/289) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260041538) |
| api | [#10575](https://github.com/flashinfer-ai/flashinfer/pull/10575) | [#290](https://github.com/kangbintNV/flashinfer/pull/290) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260054486) |
| api | [#10565](https://github.com/flashinfer-ai/flashinfer/pull/10565) | [#291](https://github.com/kangbintNV/flashinfer/pull/291) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260075216) |
| api | [#10547](https://github.com/flashinfer-ai/flashinfer/pull/10547) | [#292](https://github.com/kangbintNV/flashinfer/pull/292) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260098960) |
| api | [#10526](https://github.com/flashinfer-ai/flashinfer/pull/10526) | [#293](https://github.com/kangbintNV/flashinfer/pull/293) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260167750) |
| api | [#10505](https://github.com/flashinfer-ai/flashinfer/pull/10505) | [#294](https://github.com/kangbintNV/flashinfer/pull/294) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260182381) |
| api | [#10496](https://github.com/flashinfer-ai/flashinfer/pull/10496) | [#295](https://github.com/kangbintNV/flashinfer/pull/295) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260265681) |
| api | [#10474](https://github.com/flashinfer-ai/flashinfer/pull/10474) | [#296](https://github.com/kangbintNV/flashinfer/pull/296) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260285311) |
| api | [#10472](https://github.com/flashinfer-ai/flashinfer/pull/10472) | [#297](https://github.com/kangbintNV/flashinfer/pull/297) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260308824) |
| api | [#10460](https://github.com/flashinfer-ai/flashinfer/pull/10460) | [#298](https://github.com/kangbintNV/flashinfer/pull/298) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260318472) |
| api | [#10457](https://github.com/flashinfer-ai/flashinfer/pull/10457) | [#299](https://github.com/kangbintNV/flashinfer/pull/299) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260406370) |
| api | [#10448](https://github.com/flashinfer-ai/flashinfer/pull/10448) | [#300](https://github.com/kangbintNV/flashinfer/pull/300) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260420190) |
| api | [#10442](https://github.com/flashinfer-ai/flashinfer/pull/10442) | [#301](https://github.com/kangbintNV/flashinfer/pull/301) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260492577) |
| api | [#10434](https://github.com/flashinfer-ai/flashinfer/pull/10434) | [#302](https://github.com/kangbintNV/flashinfer/pull/302) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260510297) |
| api | [#10411](https://github.com/flashinfer-ai/flashinfer/pull/10411) | [#303](https://github.com/kangbintNV/flashinfer/pull/303) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260522629) |
| api | [#10409](https://github.com/flashinfer-ai/flashinfer/pull/10409) | [#304](https://github.com/kangbintNV/flashinfer/pull/304) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260536635) |
| api | [#10389](https://github.com/flashinfer-ai/flashinfer/pull/10389) | [#305](https://github.com/kangbintNV/flashinfer/pull/305) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260612414) |
| api | [#10379](https://github.com/flashinfer-ai/flashinfer/pull/10379) | [#306](https://github.com/kangbintNV/flashinfer/pull/306) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260630243) |
| api | [#10378](https://github.com/flashinfer-ai/flashinfer/pull/10378) | [#307](https://github.com/kangbintNV/flashinfer/pull/307) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260703076) |
| api | [#10377](https://github.com/flashinfer-ai/flashinfer/pull/10377) | [#308](https://github.com/kangbintNV/flashinfer/pull/308) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260722875) |
| api | [#10374](https://github.com/flashinfer-ai/flashinfer/pull/10374) | [#309](https://github.com/kangbintNV/flashinfer/pull/309) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260737857) |
| api | [#10371](https://github.com/flashinfer-ai/flashinfer/pull/10371) | [#310](https://github.com/kangbintNV/flashinfer/pull/310) | success | compatible_or_no_risk | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260745339) |
| bot | [#10588](https://github.com/flashinfer-ai/flashinfer/pull/10588) | [#281](https://github.com/kangbintNV/flashinfer/pull/281) | error | native no-reply: service_error; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49262897172) |
| bot | [#10479](https://github.com/flashinfer-ai/flashinfer/pull/10479) | [#311](https://github.com/kangbintNV/flashinfer/pull/311) | success | native no-reply: docs_only; local: docs_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260913624) |
| bot | [#10313](https://github.com/flashinfer-ai/flashinfer/pull/10313) | [#312](https://github.com/kangbintNV/flashinfer/pull/312) | success | native no-reply: docs_only; local: docs_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260927529) |
| bot | [#10269](https://github.com/flashinfer-ai/flashinfer/pull/10269) | [#313](https://github.com/kangbintNV/flashinfer/pull/313) | success | native no-reply: docs_only; local: docs_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260933896) |
| bot | [#3942](https://github.com/flashinfer-ai/flashinfer/pull/3942) | [#314](https://github.com/kangbintNV/flashinfer/pull/314) | success | native no-reply: docs_only; local: docs_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260955591) |
| bot | [#7700](https://github.com/flashinfer-ai/flashinfer/pull/7700) | [#315](https://github.com/kangbintNV/flashinfer/pull/315) | success | native no-reply: docs_only; local: docs_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49260966885) |
| bot | [#10585](https://github.com/flashinfer-ai/flashinfer/pull/10585) | [#316](https://github.com/kangbintNV/flashinfer/pull/316) | success | native no-reply: cpu_only; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261011105) |
| bot | [#10584](https://github.com/flashinfer-ai/flashinfer/pull/10584) | [#317](https://github.com/kangbintNV/flashinfer/pull/317) | success | native no-reply: cpu_only; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261083894) |
| bot | [#10263](https://github.com/flashinfer-ai/flashinfer/pull/10263) | [#318](https://github.com/kangbintNV/flashinfer/pull/318) | success | native no-reply: cpu_only; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261099806) |
| bot | [#10255](https://github.com/flashinfer-ai/flashinfer/pull/10255) | [#319](https://github.com/kangbintNV/flashinfer/pull/319) | success | native no-reply: cpu_only; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261118969) |
| bot | [#7624](https://github.com/flashinfer-ai/flashinfer/pull/7624) | [#320](https://github.com/kangbintNV/flashinfer/pull/320) | success | native no-reply: benchmark_only; local: benchmark_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261131902) |
| bot | [#5046](https://github.com/flashinfer-ai/flashinfer/pull/5046) | [#321](https://github.com/kangbintNV/flashinfer/pull/321) | success | native no-reply: benchmark_only; local: benchmark_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261144967) |
| bot | [#10557](https://github.com/flashinfer-ai/flashinfer/pull/10557) | [#322](https://github.com/kangbintNV/flashinfer/pull/322) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261229538) |
| bot | [#10552](https://github.com/flashinfer-ai/flashinfer/pull/10552) | [#323](https://github.com/kangbintNV/flashinfer/pull/323) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261244795) |
| bot | [#10551](https://github.com/flashinfer-ai/flashinfer/pull/10551) | [#324](https://github.com/kangbintNV/flashinfer/pull/324) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261250081) |
| bot | [#10485](https://github.com/flashinfer-ai/flashinfer/pull/10485) | [#325](https://github.com/kangbintNV/flashinfer/pull/325) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261329351) |
| bot | [#10414](https://github.com/flashinfer-ai/flashinfer/pull/10414) | [#326](https://github.com/kangbintNV/flashinfer/pull/326) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261372871) |
| bot | [#10373](https://github.com/flashinfer-ai/flashinfer/pull/10373) | [#327](https://github.com/kangbintNV/flashinfer/pull/327) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261387122) |
| bot | [#10369](https://github.com/flashinfer-ai/flashinfer/pull/10369) | [#328](https://github.com/kangbintNV/flashinfer/pull/328) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261461527) |
| bot | [#10368](https://github.com/flashinfer-ai/flashinfer/pull/10368) | [#329](https://github.com/kangbintNV/flashinfer/pull/329) | success | native no-reply: command_missing; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261472308) |
| bot | [#10586](https://github.com/flashinfer-ai/flashinfer/pull/10586) | [#330](https://github.com/kangbintNV/flashinfer/pull/330) | success | native no-reply: service_error; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261486814) |
| bot | [#10578](https://github.com/flashinfer-ai/flashinfer/pull/10578) | [#331](https://github.com/kangbintNV/flashinfer/pull/331) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261502471) |
| bot | [#10577](https://github.com/flashinfer-ai/flashinfer/pull/10577) | [#332](https://github.com/kangbintNV/flashinfer/pull/332) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261579700) |
| bot | [#10529](https://github.com/flashinfer-ai/flashinfer/pull/10529) | [#333](https://github.com/kangbintNV/flashinfer/pull/333) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261593251) |
| bot | [#10520](https://github.com/flashinfer-ai/flashinfer/pull/10520) | [#334](https://github.com/kangbintNV/flashinfer/pull/334) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261615274) |
| bot | [#10519](https://github.com/flashinfer-ai/flashinfer/pull/10519) | [#335](https://github.com/kangbintNV/flashinfer/pull/335) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261643686) |
| bot | [#10518](https://github.com/flashinfer-ai/flashinfer/pull/10518) | [#336](https://github.com/kangbintNV/flashinfer/pull/336) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261712673) |
| bot | [#10494](https://github.com/flashinfer-ai/flashinfer/pull/10494) | [#337](https://github.com/kangbintNV/flashinfer/pull/337) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261733223) |
| bot | [#10491](https://github.com/flashinfer-ai/flashinfer/pull/10491) | [#338](https://github.com/kangbintNV/flashinfer/pull/338) | success | native no-reply: service_error; local: gpu_required | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261752812) |
| bot | [#10490](https://github.com/flashinfer-ai/flashinfer/pull/10490) | [#339](https://github.com/kangbintNV/flashinfer/pull/339) | success | native no-reply: service_error; local: cpu_only | [run](https://github.com/kangbintNV/flashinfer/actions/runs/49261769835) |

## Pilot evidence

- [Initial harness timeout configuration error](https://github.com/kangbintNV/flashinfer/actions/runs/49259075911): corrected experiment configuration from 480 to 360 seconds; checker source unchanged.
- [Existing-secret hosted request](https://github.com/kangbintNV/flashinfer/actions/runs/49259382744): HTTP 403.
- [Current-credential hosted request](https://github.com/kangbintNV/flashinfer/actions/runs/49259904085): HTTP 403.
- [Minimal hosted probe and retained formal error](https://github.com/kangbintNV/flashinfer/actions/runs/49260483279): HTTP 403.
- [Retest after user rotated INFERENCE_API_KEY](https://github.com/kangbintNV/flashinfer/actions/runs/49262897172): workflow reads the existing secret; both minimal probe and actual checker request still return HTTP 403. Secret update at 10:14:23 UTC preceded this 10:15:01 UTC dispatch.

## Hosted/local request comparison after secret rotation

The [dedicated hosted diagnostic](https://github.com/kangbintNV/flashinfer/actions/runs/49263576843) repeated the successful local smoke-test request format. OpenAI and Azure Luna routes were each tested with the default Python User-Agent and the checker User-Agent. Local: 4/4 HTTP 200 with the requested response; hosted: 4/4 HTTP 403. The hosted response is an HTML page with `Server: awselb/2.0`, which points toward an ingress access policy; the exact gateway rule has not been confirmed. Changing model channel or User-Agent did not resolve it.

The current hosted secret is present and has no outer whitespace, line breaks, outer quotes or duplicated Bearer prefix. Its value cannot be read back for comparison. Local requests use the shared environment OPENAI_API_KEY; hosted requests use the current repository INFERENCE_API_KEY. Earlier experiments also copied a locally working credential into a temporary hosted secret and received HTTP 403.

- [Local probe evidence](inference-local-probe.json)
- [Hosted probe evidence](inference-hosted-probe.json)
