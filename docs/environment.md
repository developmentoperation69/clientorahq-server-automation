# Lab Environment Documentation

## 1. Overview

This lab was created to practice Linux server administration, SSH connectivity, user management, and security assessment as part of the ClientoraHQ DevOps Internship.

## 2. Infrastructure

| Component | Details |
|---|---|
| Host OS | Linux Mint 22.3 |
| Container Runtime | Docker |
| Container Image | Ubuntu 24.04 |
| Machine 1 | chq-lab-machine1 |
| Machine 2 | chq-lab-machine2 |
| Internal Hostnames | lab-machine1, lab-machine2 |
| Network | chq-lab-network |
| Dedicated Account | devops |
| SSH Authentication | ED25519 public key |

## 3. Network Architecture

Both Ubuntu containers are connected to the user-defined Docker network:

`chq-lab-network`

Machine 1 communicates with Machine 2 using its Docker DNS hostname:

`chq-lab-machine2`

SSH connection:

`ssh devops@chq-lab-machine2`

## 4. User and Privilege Configuration

A dedicated `devops` user was created on both containers.

The user was added to the sudo group and sudo access was verified.

## 5. SSH Configuration

OpenSSH Server was installed on both containers.

The SSH daemon was started manually inside each container.

An ED25519 key pair was generated on Machine 1. Its public key was installed on Machine 2.

Passwordless SSH connectivity was successfully verified.

## 6. Security Capability Assessment

Both containers were inspected using `capsh`.

The containers do not have the `CAP_NET_ADMIN` capability.

This limits network-level administration, including reliable firewall rule management from inside these containers.

## 7. Environment Limitations

These systems are Docker containers, not independent virtual machines.

They share the Linux host kernel and have restricted capabilities.

Firewall and Fail2ban protection are therefore not considered completed in this lab.

A suitable virtual machine environment is required to validate those controls properly.
