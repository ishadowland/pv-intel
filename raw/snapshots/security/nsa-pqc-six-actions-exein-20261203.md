<!-- 原文快照 · 自动归档，请勿手工编辑 -->
<!-- source_url: https://www.exein.io/blog/nsa-post-quantum-cryptography-firmware -->
<!-- fetched_at: 2026-12-04 07:12:25 -->
<!-- sha256: 62c2a7330a82a0a59b2ab22ce7686d4822ee0828122b2b2b24be2cdb5e5e7c94 -->

NSA Post-Quantum Advisory: Check Your Firmware Keys | Exein

Home
Platform

Industries

Resources

Company

Login

Book a demo

TL;DR

The NSA has urged owners, operators and vendors of National Security Systems (NSS) to "immediately accelerate the transition to post-quantum cryptography (PQC)" 3 , 4 , and published a seven-page advisory, "Immediate Actions to Push Toward Post-Quantum", with six actions to take 1 .

On December 2, 2026, the Office of the National Cyber Director (ONCD), the NSA and CISA said in a joint statement that "American AI companies have disclosed discoveries that impact the security of some cryptography currently in use", and that these advances "do not present an immediate and widespread threat to that cryptography" 2 .

The advisory's first action is an inventory: record which algorithms each system uses, "particularly checking for algorithms not approved in CNSA 2.0 or CNSA 1.0" 1 .

For connected devices, that inventory has to reach into the firmware, which the advisory names repeatedly 1 . Exein Analyzer inspects the firmware image you ship, without source code 6 , and can detect whether it uses weak encryption schemes.

What happened

The joint statement from ONCD, NSA and CISA says that the latest generation of AI models "has demonstrated the capability to solve some of the most complex and previously unsolved problems", and that companies have disclosed discoveries affecting some cryptography in use 2 . The agencies' current assessment, made in consultation with those companies, is that there is no "immediate and widespread threat" 2 . The statement does not name an algorithm 2 .

Adversaries are "already collecting encrypted information to decrypt once the capabilities become available."

NSA, as reported by The Record 3

Data encrypted today with an algorithm that fails later is exposed retroactively.

The advisory itself is a checklist. It does not describe the discoveries, and it does not say that any algorithm is broken. It frames its actions as part of "accelerating PQC transition in line with Executive Order 14412" 1 . Its stated purpose concerns National Security Systems, the Department of War and the Defense Industrial Base, and it adds that the information "may be shared broadly to reach all appropriate stakeholders" 1 .

The UK's National Cyber Security Centre responded the same day, saying the US advisory "reinforces the need for organisations to take urgent action in line with NCSC timelines for migration to post-quantum cryptography" 5 . It pointed organisations to its migration timelines, with the highest-priority actions due "by 1st January 2031", and advised a measured approach for most users and systems 5 .

What the advisory asks for

The six actions are "ordered to emphasize quick wins with the broadest reach first" 1 . The ones that touch firmware directly are highlighted.

NSA advisory · six actions

Inventory where cryptography is currently used. Enumerate systems that use cryptography, including TLS, IPsec, SSH, PKI/certificates, code signing, Wi-Fi, and identity credentials , and record the algorithms each uses for key establishment, signatures and certificates. The examples of what to look for are DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography .

Move TLS services to TLS 1.3 with approved crypto profiles. Enable PQC settings where available, and otherwise use the strongest approved classical options . On hybrids: If needing a hybrid key exchange, configure according to IETF RFC 10024 specifications.

Stand up PQC certificate authorities and roots of trust. While updating, verify the use of RSA 3K or P-384 as the base size for roots . A footnote adds that 2K may be required for legacy support in certain instances .

Replace or reconfigure certificates, PKI and code signing. Firmware This includes: Re-sign software, firmware, and update packages using the new algorithms.

Update and upgrade software and firmware to enable PQC. Firmware Afterwards, configure the product to exclusively use the approved cryptography profile. Do not leave non-PQC defaults in place. Where no update exists, operators are told to contact vendors to assess products' PQC readiness .

Triage non-upgradable systems and add live detection for residual weak cryptography. Isolate what cannot be fixed, and write a mitigation plan per product. An interim solution may be to update to use CNSA 1.0 algorithms.

The appendix lists the targets 1 . CNSA 2.0 is the suite approved for National Security Systems, and the older CNSA 1.0 suite is the interim fallback.

Algorithm suites in the NSA advisory appendix [1]

Use CNSA 2.0 (target) CNSA 1.0 (interim fallback)

Key establishment ML-KEM-1024 ECDH on P-384; Diffie-Hellman with a minimum 3072-bit modulus

Signatures ML-DSA-87 ECDSA on P-384; RSA with a minimum 3072-bit modulus

Firmware and software signing LMS and XMSS, allowed specifically "for digitally signing firmware and software" —

Symmetric and hashing AES with 256-bit keys; SHA-384 or SHA-512 —

Why the inventory has to reach the firmware

Firmware appears throughout the advisory: in the re-signing step, in the update step, and in the appendix, where ML-DSA is listed for "signing firmware and software" 1 . Action 4 also asks operators to install vendor packages "to ensure that systems recognize future updates signed with the new certificates" 1 . For a device manufacturer, those lines are about your signing keys and your update mechanism, and where a product has no update available, action 5 tells its operators to ask the vendor about PQC readiness.

A TLS server shows what it negotiates to anyone who connects to it. The algorithm that verifies a firmware update, and the keys and certificates stored inside an image, are not visible from the network. They are in the libraries, binaries and filesystem of the firmware itself. The advisory's inventory step cites a CISA, NSA and NIST document on "Automated Post-Quantum Cryptography Discovery and Inventory Tools" 1 .

Visible from the network
A TLS server

Negotiated protocol version

Key exchange and cipher suite

The certificate it presents

Anyone who connects can see it.

Inside the firmware image
A connected device

The algorithm that verifies updates

Signing keys and root-of-trust anchors

Certificates, keystores and SSH keys

TLS and OpenSSL configuration

Found only by inspecting the image itself.

Finding out late has a cost: for products that cannot be upgraded, the advisory lists "hardware refresh" as a path forward 1 .

Checking your firmware with Exein Analyzer

Exein Analyzer works on the artifact itself. It inspects your final firmware directly, or ingests your SBOM when the binary isn't available, with no source code required, across Linux, RTOS, Docker, and it integrates with Yocto, Buildroot and CI/CD pipelines.

Analyzer scans the whole filesystem of the firmware image and lists the cryptographic material stored in it:

Private and public keys, such as RSA, ECDSA and Ed25519

X.509 certificates, including code-signing and device-identity certificates, certificate chains and trust anchors

Keystores (PKCS#12, JKS, BKS) and SSH keys

Cryptographic configuration: TLS and OpenSSL configuration files and cipher suite definitions

For each item, Analyzer reports the file path, the type, the algorithm, the key size and the certificate issuer. Since the December 2026 release, each key also gets a Quantum Risk level based on NSA CNSA 2.0, on new scans.

Exein Analyzer · cryptographic material

Quantum risk found RSA-2048 · client.cert.pem
At risk

Quantum risk found ECDSA P-256 · update-signing.pub
At risk

Below CNSA 2.0 level AES-128 · storage.key
Weak

Approved by CNSA 2.0 ML-DSA-87 · rootfs-verity.pub
Safe under CNSA 2.0

Illustrative results. Quantum Risk is based on NSA CNSA 2.0 and appears on new scans.

At risk A quantum computer can break the algorithm, for example RSA and ECC.

Weak The algorithm resists quantum attacks, but it is below the CNSA 2.0 level, for example AES-128.

Safe under CNSA 2.0 CNSA 2.0 approves the algorithm, for example ML-KEM-1024, ML-DSA-87 or LMS.

Unknown Analyzer can't rate the algorithm.

Analyzer also flags classical weaknesses: keys below modern minimums (for example RSA under 2048 bits), deprecated curves, SHA-1 and MD5 signatures, RC4 and DES, expired and self-signed certificates, and keys stored in unexpected locations.

Would a P-256 or Ed25519 key be reported?

Yes. Both are elliptic-curve algorithms, so Analyzer lists them with Quantum Risk "At risk". The same applies to RSA-3072 and P-384 keys: the advisory accepts them as the CNSA 1.0 interim fallback, but a quantum computer can still break them, so Analyzer marks them At risk too.

Exein Ray, the AI agent in Analyzer, can summarize the result: ask it "What is my post-quantum risk?"

What to do now

Inventory, including inside firmware images 1 . Upload each firmware image to Exein Analyzer. Its Cryptographic Material analysis lists every key, certificate and keystore in the image, with the algorithm type and the Quantum Risk of each key.

Fix key exchange first. Valsorda's advice is to move TLS connections to a post-quantum hybrid ( X25519MLKEM768 ), because key exchange is the part exposed to data being collected now and decrypted later 4 . Analyzer lists the TLS and OpenSSL configuration files and the cipher suite definitions in the image, so you know where to change the settings.

Then authentication and signing. Go to ML-DSA where you can, and to RSA 3072 or P-384 where you cannot yet 1 , 4 . In Valsorda's words, "auth is secure only once you don't have any vulnerable anchors" 4 . Start with At risk keys that sign firmware or anchor the root of trust. After you re-sign, scan the new image again to confirm that no At risk keys remain in those roles.

Make sure you can update things 4 . Every later step depends on being able to ship new cryptography to devices in the field. Add Analyzer to your CI/CD pipeline so that every release is checked before it ships, and ask Exein Ray "What is my post-quantum risk?" for a summary of each scan.

Check your firmware
To check your own firmware for weak cryptography, log into Exein Analyzer and re-scan your image. If you don't yet have an Exein license, contact the Exein team for an Analyzer demo.

Open Exein Analyzer
Request a demo

How Exein is handling its own migration

We are applying the same advice to our own products. Exein is moving the Exein platform and our Runtime agents to post-quantum protection against "harvest now, decrypt later" attacks. Full coverage of the Exein platform is expected by the end of 3 December 2026 (CET). A new release of our Runtime agents (Photon, Linux Lite, Pulsar, ESP32-IDF, Zephyr) with post-quantum protection for the agent connection is also expected by the end of 3 December 2026 (CET).

FAQ

What does Quantum Risk mean in Exein Analyzer?

It shows how exposed the algorithm of each key is to quantum attacks, based on NSA CNSA 2.0. At risk: a quantum computer can break it. Weak: it resists quantum attacks but is below the CNSA 2.0 level. Safe under CNSA 2.0: CNSA 2.0 approves it. Unknown: Analyzer can't rate the algorithm.

If all my keys are Safe under CNSA 2.0, is my product CNSA 2.0 compliant?

No. Analyzer rates the algorithms of the keys it finds in the scanned image. It does not assess the full product or certify compliance.

Why do my older scans not show Quantum Risk?

The new columns show on scans made after the release. Scan the firmware again to see them.

Does the NSA advisory say that any algorithm is broken?

No. The advisory does not describe the recent discoveries and does not say that any algorithm is broken. The joint statement from ONCD, NSA and CISA says the advances "do not present an immediate and widespread threat" to the cryptography in use.

Why does firmware matter for post-quantum migration?

The keys that verify firmware updates and anchor a device's root of trust are stored inside the firmware image, where they are not visible from the network, and they can be hard to change once a device ships. The advisory asks to re-sign software, firmware and update packages with the new algorithms, and lists hardware refresh as a path for products that cannot be upgraded.

References

NSA, Cybersecurity Advisory "Immediate Actions to Push Toward Post-Quantum", PP-26-4956, Ver 1.0, Dec 2026. media.defense.gov

ONCD, NSA and CISA, "Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities", Dec 2, 2026. cisa.gov

Martin Matishak and Alexander Martin, The Record, "Feds: AI firms disclosed 'recent discoveries' on cryptography; NSA wants quicker switch to quantum resistance", Dec 2, 2026. therecord.media

Filippo Valsorda, "What to Make of the NSA Advisory", Dec 2, 2026. words.filippo.io

NCSC, "NCSC advises urgent action on migration to post-quantum cryptography", Dec 2, 2026. ncsc.gov.uk

Exein, "Exein Analyzer". exein.io

Share this resource

Thank you for your interest.

Download

Your download will begin automatically. If it doesn’t,

click here to download it manually .

Oops! Something went wrong while submitting the form.

You’re subscribed

We’ll keep you updated with the latest from Exein.

Oops! Something went wrong while submitting the form.

Explore More

News & Partnerships

December 2, 2026
·
4
min read

Exein and Marubun partner to bring Physical AI security to Japanese manufacturers

Read more

News & Partnerships

Read more

Tech

November 24, 2026
·
3
min read

Triage Firmware Vulnerabilities Faster with with Exein Ray

Read more

Tech

Read more

Tech

November 24, 2026
·
3
min read

Introducing Exein Ray: the AI agent that makes firmware security easier

Read more

Tech

Read more

Built by you, trusted by your customers, secured by Exein

Request a demo

No items found.

No items found.

No items found.
