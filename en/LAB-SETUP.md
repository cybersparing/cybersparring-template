# Virtual machine lab setup
Default network 192.168.56.0/29; mask 255.255.255.248; broadcast .7. No gateway or DNS on the lab adapter; disable DHCP. RED .1/.2; reserve .3; BLUE .4/.5; reserve or host .6. Coordinate a different private /29 if needed.

## Internal Network (preferred)
Power off VMs. In VirtualBox enable an adapter on each, choose Internal Network and identical unique name (e.g. cs-lab), check cable connected; promiscuous mode Deny unless authorized. Disable other adapters during sparring. Configure persistent static guest addresses. No bridged adapter or port forwarding. Works only on one physical host.

## Host-only
Create a Host-only network with host .6/29, DHCP disabled. Attach VMs and assign addresses above. Disable host routing, ICS and bridging. Host is not a target. Host-only does not connect different laptops.

## Verification
Use persistent guest network configuration. Linux: `ip -br address`, `ip route`; Windows: `Get-NetIPConfiguration`, `Get-NetRoute -AddressFamily IPv4`. Check the actual service from RED, e.g. `curl http://192.168.56.4:8080/`. ICMP may be blocked. A service bound only to localhost is unreachable remotely. Restart and recheck. Record VM settings and checks in blue/environment.md; share only necessary connectivity and acceptance details in common/handover.md. Short command output is enough; screenshots are optional. Take a snapshot. Install updates using temporary controlled NAT before disconnecting it. Never expose vulnerable systems publicly. For different hosts follow [HANDOVER](HANDOVER.md).
