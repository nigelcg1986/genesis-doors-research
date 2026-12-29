# Genesis Doors — AI-assisted operating system experiment

Research progress report — 29 December 2026. Documentation only.

## Why I started this

I woke up on Christmas Day with an idea: could AI build a standalone operating system with a local Qwen model as its intelligence, without Windows or Linux underneath? I'm not a software engineer and have left the technical work to AI while I've directed the project and taken part in supervised tests. This is a personal hobby experiment, not a production-ready operating system.

## What has been demonstrated

| Evidence | Result | Limits |
| --- | --- | --- |
| Physical bare-metal CPU inference (27 December) | The prototype booted on my physical Intel PC and produced Qwen's next token “Paris” in roughly seven seconds. Model integrity checks passed. | CPU-only inference using firmware-provided display output; not Radeon compute. Owner-recorded evidence, not independently reproduced. |
| Physical Radeon observations | The RX 7900 XTX was identified and consistent read-only observations were recorded. | Detection does not prove native ownership or safe GPU execution. |
| Offline GPU software tests | A compiled arithmetic workload and supporting components passed isolated tests. | Arithmetic completion was simulated; no physical Radeon calculation is claimed. |
| Supported-driver reference | Numerical calculations passed under AMD's supported Windows driver. A short Qwen3-Coder-30B-A3B reference produced 137 completion tokens in 3.08 seconds. | Windows reference only; not standalone inference or a general performance benchmark. |
| Desktop development | Ten desktop views, local CPU inference, and early networking and media features tested in isolated environments. | Not yet a complete everyday OS or physical internet/media qualification. |

## Latest CPU application progress (29 December)

The Aurora desktop and Qwen 0.6B now run together as a native 64-bit application on Windows and inside an isolated FreeBSD guest. The virtual FreeBSD keyboard entered “The capital of Germany is” and Qwen genuinely produced “Berlin.” A second response was cancelled using F12 before it was displayed. Loading progress was visible, model release was verified, and the application and guest exited cleanly.

The hosted tests use FreeBSD and Windows as independent test environments, not as replacements for the original standalone kernel. These results do not demonstrate an integrated standalone boot, a physical GPU calculation, or operation of a larger model. Cancellation is cooperative rather than instantaneous.

## Where advice would help

The main challenge remains qualifying experimental GPU compute safely. I'd appreciate advice from an experienced operating-system or GPU-driver engineer about independent evidence for memory isolation, reliable failure recovery and firmware-controlled thermal protection, and how best to distinguish physical execution from simulation on dedicated equipment.

I'm not asking for confidential information or instructions to bypass protections. No native GPU activation is being claimed. All source code, private test logs and personal data remain private. I am not claiming a world first.

Thanks for any advice.
