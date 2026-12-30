# Ubuntu and Docker homelab

I maintain an Ubuntu Server homelab with more than ten containerized services and several terabytes of storage. The part I troubleshoot most closely is the boundary between the host and its containers: a service can start even when its expected storage or network path is unavailable.

## How the pieces fit together

```text
Remote administration
  Tailscale SSH for the shell      XRDP + XFCE for a desktop
             |                              |
             +---------- Ubuntu Server -----+
                              |
                       Docker Compose
                         /          \
           Docker networks         Persistent data
           and VPN routing         Volumes and bind mounts
```

The diagram separates three tasks: reaching the host, routing service traffic and keeping data available when containers change. It shows the logical design, not the machine's actual network addresses or routes.

| Task | Configuration choice | What I check |
| --- | --- | --- |
| Run multiple services | Docker Compose, environment variables and service dependencies | Whether the service starts and its dependencies are ready |
| Keep data across restarts | Persistent volumes and bind mounts on multi-terabyte storage | Whether the expected filesystem is mounted and the service can read its data |
| Manage network paths | Docker networks and VPN routing | Whether the affected service uses its intended network path |
| Administer the server | Tailscale SSH and XRDP with XFCE | Whether the issue affects host access or just the desktop session |

## Troubleshooting a service that starts with missing data

This is the sequence I would use to distinguish a storage problem from an application fault.

1. **Check the host mount first.** Use `findmnt -T <host-path>` to see which filesystem backs the directory. A directory can still exist when the intended disk is absent.
2. **Compare the paths.** Check that the bind mount points to the expected host directory and that the application reads the corresponding container path.
3. **Check access.** Compare the service account’s permissions with the directory owner and group. A permission error and an empty folder can look similar in the application.
4. **Verify persistence.** With a non-sensitive test file, confirm that the service sees the same data after a controlled restart. Avoid writing to the wrong filesystem while troubleshooting.

For a remote desktop problem, I start with a separate SSH check. A working shell narrows the investigation to the desktop service, session or connection path. It does not prove that XRDP is reachable.

## Scope

This is a personal lab. The deployment repository stays private because it contains host-specific configuration. This overview omits live addresses, credentials, storage locations and service endpoints.

[Back to the labs](README.md)
