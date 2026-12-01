# FAQ — CyberSparring

## Does the application need a frontend?
No. A REST API or another interface is sufficient if RED can verify that the application responds from outside the VM within the isolated lab. Internet exposure is not required.

## When is the application due?
The application is not submitted as a separate product unless the organizer requires it. BLUE deploys a working target on the designated lab workstation before RED testing. Mandatory HANDOVER confirms availability. The organizer sets the schedule.

## When is documentation due?
After JOINT, including discussion and lessons learned. The organizer specifies the deadline and submission method.

## Where is the documentation template?
Use the [template repository](https://github.com/cybersparing/cybersparring-template), select Use this template and create a private working copy. See the [student guide](STUDENT-GUIDE.md) and [SQLite worked example](examples/sqlite-security/README.md).

## Can I choose the VM operating system and hypervisor?
Choose an OS compatible with scenario requirements and the available hypervisor. For classes using Oracle VirtualBox, prepare a compatible VM. See [LAB-SETUP](LAB-SETUP.md).

## Can I use Docker inside a VM?
Yes, if the scenario permits it. It is not required. Prefer a simple portable deployment; justify any additional container layer. BLUE is responsible for container startup, persistent configuration and service availability from outside the VM within the isolated lab. Docker inside a VM does not inherently require nested virtualization. RED should not deploy or repair BLUE's environment.

[HANDOVER](HANDOVER.md) · [Student guide](STUDENT-GUIDE.md)

## Where can I ask a question?
Check this FAQ and [existing issues](https://github.com/cybersparing/cybersparring-template/issues) first. If you cannot find an answer, choose [New issue → Question](https://github.com/cybersparing/cybersparring-template/issues/new/choose). You can write in English or Polish. Do not publish private team records, passwords or test results. For questions about your specific class or target, contact your instructor privately.
