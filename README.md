# ClientoraHQ – Server Automation & Security Lab

## Project Overview

This repository documents a hands-on Linux server administration and security lab developed as part of the ClientoraHQ DevOps Internship.

The lab covers Linux user management, sudo privileges, SSH configuration, Docker networking, and SSH key-based authentication.

## Lab Environment

| Component | Configuration |
|---|---|
| Operating System | Ubuntu 24.04 |
| Machine 1 | lab-machine1 |
| Machine 2 | lab-machine2 |
| Dedicated User | devops |
| Container Runtime | Docker |
| Network | chq-lab-network |
| SSH Authentication | ED25519 key-based |

## Completed Work

- Created two Ubuntu 24.04 Docker containers.
- Created dedicated devops users on both machines.
- Configured sudo privileges.
- Installed and started OpenSSH Server on both machines.
- Created a user-defined Docker network.
- Established SSH connectivity between both machines.
- Generated an ED25519 SSH key pair.
- Installed the public key on Machine 2.
- Verified passwordless SSH authentication.
- Verified remote user identity and hostname.
- Inspected Linux container capabilities.

## SSH Verification

Connection command:

```bash
ssh devops@chq-lab-machine2
```

Verified remote identity:

```text
whoami
devops

hostname
lab-machine2
```

## Security Assessment

Both containers lack the CAP_NET_ADMIN capability.

Consequently, actual firewall rule management and network-level IP blocking cannot be reliably demonstrated inside this Docker environment.

UFW and Fail2ban protection are not marked as completed.

A properly configured virtual machine or host environment is required for validating these security controls.

## Environment Limitations

This lab uses Docker containers rather than independent virtual machines.

Both containers share the Linux host kernel. The user-defined Docker network provides container-to-container connectivity but does not provide the same isolation as full virtual machines.

## Repository Structure

```text
clientorahq-server-automation/
├── README.md
├── docs/
├── scripts/
└── evidence/
```

## Project Status

- [x] Ubuntu lab environment
- [x] Dedicated user management
- [x] Sudo configuration
- [x] SSH server setup
- [x] Private Docker networking
- [x] SSH key-based authentication
- [x] Capability assessment
- [ ] Firewall configuration and verification
- [ ] Fail2ban configuration and testing
- [ ] Final evidence collection

## Internship Information

**Organization:** ClientoraHQ

**Task:** Server Automation & Monitoring Platform

**Focus:** Linux Administration, SSH, Networking and Security Hardening
