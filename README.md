# Genesis Doors — AI-assisted operating system experiment

**Research update: 30 December 2026.** A personal hobby project, not a product release.

I woke up on Christmas Day with an idea: could AI help build a standalone operating system with a local Qwen model as its intelligence, without Windows or Linux underneath? I'm not a software engineer. I've directed the project, let AI do the technical work, and taken part in supervised tests on my own PC.

This page separates what has actually run on physical hardware from virtual tests and supported-driver reference results.

## Physical CPU milestones

| When | What actually happened | What it proves |
| --- | --- | --- |
| 27 Dec — R184P | The original prototype booted its own kernel, exited UEFI boot services and produced Qwen's fixed next token, **Paris**, in roughly seven seconds. Model checks passed. | A particular CPU-only fixed-prompt result on the physical PC, with firmware-provided display output. Not interactive desktop or GPU inference. |
| 30 Dec — M141 | A separate UEFI firmware application displayed the Aurora interface and genuinely produced the fixed **Paris** token. It returned to the firmware menu. | Physical CPU inference in a firmware-native application; no Windows or Linux running underneath. It did not take over from UEFI. |
| 30 Dec — M144 | I typed **2+2?** myself. Qwen answered **2 + 2 = 4**. The application cleared its working memory and returned to the firmware menu. | One real, owner-entered question on physical hardware, using firmware services. |
| 30 Dec — M147 | I asked how many eyes a dog has, then how many for two. Qwen answered two and then correctly explained four in total. Both answers committed, and the application cleaned up after cancellation and returned to the firmware menu. | Two bounded questions with context on the physical PC, still a firmware-native application. Not a general-purpose operating system, unrestricted conversation or proof of cancellation during physical inference. |

These were owner-supervised physical tests, with original recordings and test receipts checked against the staged versions. They are **not independently reproduced by an outside engineer**. The earlier own-kernel R184P proof and the later firmware-native M141/M144/M147 demonstrations are separate achievements.

## Parallel development — isolated environments

| Test | Result | Boundary |
| --- | --- | --- |
| M148 | Four genuine Qwen replies with context retained, and a separate F12 cancellation during the fourth generation. | Isolated accelerated VM only; cooperative STOP, not a hardware watchdog. |
| M149 | Three genuine owner-entered responses committed; each produced one matching local TCP status receipt within the same isolated guest. Clean exit. | In-memory loopback only, no external peer, no remote chat and no name-recall pass in that particular session. |
| M150 | Aurora desktop navigation, calculator, notes and sample files tested in a booted guest. | Desktop-only VM preview, no model or live files. |
| M151 | Calculator result copied into Notes; session-memory save/restore and cleanup tested. | Separate VM desktop preview, RAM-only storage, not an integrated physical desktop. |
| M152 | In a single booted guest, Calculator → Notes (save a result to RAM) → genuine two-turn Qwen conversation with recall → Home → reopen Notes and recover the value. Four isolated trials passed, including STOP and idle cleanup. | Accelerated VM, not physical, persistent storage, external networking or Radeon computation. |
| Earlier networking and media work | Isolated TCP/TLS retrieval, rendering and other local feature tests passed in their respective fixtures. | No physical Ethernet, public internet, live video/audio or general-purpose desktop qualification. |

An earlier hosted Windows/FreeBSD CPU application experiment was also reported on 29 December. Hosted and virtual environments help test components independently; they are not the standalone target.

## Radeon GPU — research, not a solved driver

- The physical RX 7900 XTX was identified; consistent read-only observations were recorded. Detection is not native computation.
- A compiled arithmetic workload and related software passed offline tests. Arithmetic completion was simulated.
- Actual calculations and a short Qwen3-Coder-30B-A3B reference run succeeded under AMD's **supported Windows driver**. That was a reference comparison, not native Doors or a general-purpose performance benchmark.
- Native Radeon calculation, protected device ownership, reliable failure recovery and thermal protection remain unproven.

The custom native GPU driver is still a separate research challenge.

## Evidence and a small reproducible demo

- [Physical observations, scope and downloads](physical-evidence/INDEX.md) — previously published redacted camera excerpts and aggregate diagnostics.
- [Physical evidence limitations and integrity checks](physical-evidence/README.md) — what the included checker does and does not establish.
- [Qwen CPU-only UEFI preview](cpu-demo/Qwen-CPU-UEFI-Demo-PREVIEW.zip) — a limited isolated QEMU demonstration of the fixed Paris token. It does not include a model or the full Doors code. Read its bundled instructions and licence; it is **VM-only**, not a physical boot image or a live edition of Doors.

[New privacy-reviewed physical CPU evidence and videos](proof-2026-12-30/README.md) - three timestamped selected-still summaries and one 45-second continuous, cropped moving excerpt. Audio, personal details and surroundings removed. Hashes can establish file integrity, not prove hardware execution or replace independent reproduction.

## Attribution

Genesis Doors builds on open-source work. The CPU inference engine incorporates and adapts Alexey Fateev's [llm.asm](https://github.com/alesha-pro/llm.asm), distributed under the MIT licence. The [Qwen3-0.6B model](https://huggingface.co/Qwen/Qwen3-0.6B) is published under Apache-2.0; model weights are not included here. The isolated network foundation uses [lwIP](https://github.com/lwip-tcpip/lwip) under its BSD-style licence. The public preview includes the upstream MIT notice; other components are subject to their respective licences.

## Where advice would help

I'd appreciate technically informed independent review of the safety and evidence gaps, especially native GPU ownership, memory isolation, failure recovery, and a supported networking path to the physical system. This is still supervised research. Direct Dot-to-Doors communication, full standalone interactive operation and native GPU computation are not established.

I'm not claiming a world first or asking for confidential information or instructions to bypass protections. The full project source, private logs, model weights and original private recordings are not published here.

Thanks for any advice.
