# Firewall Configuration and Assessment

## 1. Objective

Assess firewall management capabilities in the Ubuntu Docker lab environment.

## 2. Initial UFW Check

The following command was checked on Machine 1:

```bash
sudo ufw status verbose
```

Result:

```text
sudo: ufw: command not found
```

UFW was not installed in the container.

## 3. Linux Capability Assessment

The `capsh` utility was used to inspect container capabilities.

Both containers were found to lack:

```text
CAP_NET_ADMIN
```

This capability is required for many network administration operations, including firewall rule management.

## 4. Assessment Result

Actual firewall configuration and rule enforcement could not be validated in this restricted Docker environment.

No firewall protection is claimed as completed.

## 5. Environment Limitation

Docker containers share the host kernel and operate with restricted Linux capabilities.

A properly configured virtual machine or suitable host environment is required to test firewall rules safely.

## 6. Project Status

- UFW availability checked.
- Container capabilities inspected.
- CAP_NET_ADMIN limitation identified.
- Firewall configuration remains pending.
