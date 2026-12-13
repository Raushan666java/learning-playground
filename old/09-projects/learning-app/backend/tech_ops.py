"""A 15-session Linux, networking, cloud, and operations track."""

DAYS = [
    (
        "Linux files and permissions", "Linux",
        "Read permissions and diagnose an access-denied error.",
        "Linux checks file permissions and the permissions on every directory in the path. For directories, execute permission allows traversal. Inspect the effective user before changing access. Grant the narrowest permission needed.",
        "In a local Linux lab, create a scratch directory and file. Use id, ls -ld, and stat to record ownership and modes. Compare chmod 640 and chmod 644 on your own test file.",
        ("Which command prints your user ID and group memberships?", "id"),
        ("A directory permits listing but cannot be traversed. Which permission is missing?", "execute"),
    ),
    (
        "Processes and resources", "Linux",
        "Distinguish CPU, memory, and disk problems before taking action.",
        "Treat high CPU, memory pressure, and disk exhaustion as separate hypotheses. Use top or ps to inspect processes, free for memory, and df for filesystem space. An application can run out of inodes even when data blocks are available.",
        "Run ps, free -h, df -h, and df -i locally. Write one sentence explaining what each output tells you. Compare ordinary idle utilization with a normal application running.",
        ("Which command shows filesystem capacity? Answer with the command name.", "df"),
        ("Which command shows available memory and swap? Answer with the command name.", "free"),
    ),
    (
        "Services, logs, and listening ports", "Linux",
        "Diagnose a service that is active, failed, or listening on the wrong address.",
        "A running process and a reachable service are different checks. Inspect the service state, read its recent journal, check which address the process listens on, and make a local HTTP request. A process bound to 127.0.0.1 accepts connections from the same host only.",
        "Start a temporary local service with python -m http.server 8080 --bind 127.0.0.1. Verify curl http://127.0.0.1:8080 and ss -ltn. Stop the service and compare the results.",
        ("Which command reads a systemd service journal? Answer with the command name.", "journalctl"),
        ("Which command lists listening TCP sockets with the -ltn options?", "ss"),
    ),
    (
        "IP addresses, routes, and subnets", "Networking",
        "Read a subnet and identify the next hop for traffic.",
        "A subnet prefix describes which address bits identify the network. The default route handles destinations that lack a more specific route. Diagnose the route in the client’s network namespace before blaming the server.",
        "Run ip addr and ip route on your Linux lab. Identify the interface, address prefix, and default route. Compare whether 192.168.10.10 and 192.168.10.200 share a /24 or a /25.",
        ("How many address bits identify the network in an IPv4 /24 subnet?", "24"),
        ("In which half does 192.168.10.200 fall when a /24 is divided into two /25 ranges? Answer lower or upper.", "upper"),
    ),
    (
        "DNS and HTTP troubleshooting", "Networking",
        "Separate a name resolution failure from an HTTP response.",
        "First verify what hostname resolves to. Then test connectivity and inspect the HTTP response. An HTTP 503 means a server responded, while a name resolution error occurs before any HTTP request reaches the destination.",
        "In your local lab, compare curl to a known localhost service, an unused localhost port, and a nonexistent hostname under .invalid. Record which layer failed in each case.",
        ("Which protocol resolves hostnames to IP addresses? Use its abbreviation.", "DNS"),
        ("Which HTTP status code means Service Unavailable?", "503"),
    ),
    (
        "SSH and firewall triage", "Networking",
        "Choose the next check for an SSH timeout or authentication failure.",
        "A connection timeout may come from routing, firewall rules, or an unreachable host. Permission denied after a connection points toward credentials, account policy, or key permissions. Check the error before touching firewall rules.",
        "If you have a disposable Linux VM, inspect its SSH status and local listener. Compare the expected client-to-VM network path with the host’s firewall configuration. Leave your host’s firewall and remote access settings as they are.",
        ("What is the default TCP port for SSH?", "22"),
        ("Which category fits SSH Permission denied after the server responds: routing or authentication?", "authentication"),
    ),
    (
        "Bash health checks", "Automation",
        "Use exit codes and timeouts to report failure.",
        "Shell automation should exit in a way a scheduler can understand. Zero means success. Nonzero means failure. Configure timeouts, quote variables, and check command results explicitly. An HTTP client can connect successfully while the service returns an error.",
        "Write a Bash wrapper around curl --fail --max-time 3. Run it against your own service and an unused local port. Record each exit code with echo $?.",
        ("What shell exit code conventionally means success?", "0"),
        ("What Bash expression displays the previous command's exit status?", "$?"),
    ),
    (
        "Python operations scripting", "Automation",
        "Handle network failures predictably in a small Python check.",
        "Use a request timeout and explicit errors. Report timestamp, status, and the target without logging secrets. Distinguish a failed health check from invalid configuration so operators know where to look.",
        "Build a Python CLI that takes a local URL, makes a request with a timeout, and returns zero only on success. Test a successful response, an unused port, and an invalid URL.",
        ("Which request setting limits how long a health check waits?", "timeout"),
        ("Should a failed CLI health check exit zero or nonzero?", "nonzero"),
    ),
    (
        "Git and operational changes", "Automation",
        "Review a change and produce a reversible correction.",
        "Review configuration diffs before deployment. Keep intended changes small and record why you made them. On a shared branch, a revert creates a new commit that reverses a previous change and keeps the history visible.",
        "In a disposable Git repo, commit a sample config, change its port, inspect the diff, commit it, and revert it. Explain the sequence without touching shared production history.",
        ("Which Git subcommand shows changes between versions?", "diff"),
        ("Which Git subcommand creates a new commit that reverses a previous commit?", "revert"),
    ),
    (
        "AWS EC2 and network controls", "Cloud",
        "Trace what must work for a client to reach an EC2 Linux service.",
        "Check the subnet route, the service’s address, its security group, the operating-system firewall, and the listener. An EC2 security group is a stateful traffic filter. Cloud permissions control what a user can manage and are a separate concern.",
        "Draw a client, an EC2 instance, its subnet route, security group, host firewall, and listening service. Walk through where you would investigate an SSH timeout. You can complete this as a paper lab.",
        ("What AWS traffic filter is associated with an EC2 network interface? Use its full name.", "security group"),
        ("Which AWS service provides virtual machines? Use its abbreviation.", "EC2"),
    ),
    (
        "Azure VMs and cloud monitoring", "Cloud",
        "Compare an Azure VM’s network and monitoring checks with AWS.",
        "Azure Virtual Networks contain subnets. Network security groups filter traffic on associated subnets or network interfaces. Check effective security rules, guest service status, and relevant platform metrics. Record how you would tell a platform incident from an application failure.",
        "Draw an Azure VM with a virtual network, subnet, and network security group. Compare the checks with your AWS diagram. Identify a metric and a log that help you investigate an unavailable service.",
        ("What is the abbreviation for an Azure Network Security Group?", "NSG"),
        ("What is the abbreviation commonly used for an Azure Virtual Network?", "VNet"),
    ),
    (
        "Deployment and rollback", "Operations",
        "Define enough checks to decide whether a release is healthy.",
        "Record the current version and the rollback target before deploying. Verify the process, health endpoint, and one representative user request after rollout. A database migration can make application rollback unsafe. Review compatibility and recovery before deploying.",
        "Write a five-step runbook for deploying your local FastAPI service. Include a smoke test, a rollback trigger, and how you would verify the previous version is healthy.",
        ("What is the common term for reverting a deployment to a previous version?", "rollback"),
        ("A service is running but you need a quick representative post-deploy request. What type of test is this? Answer smoke or load.", "smoke"),
    ),
    (
        "MySQL backup and recovery", "Operations",
        "Prove a backup can be restored into a separate database.",
        "A backup is useful when you can restore it and verify the result. Define a recovery point objective for tolerable data loss and a recovery time objective for tolerable downtime. Keep the rehearsal separate from live data.",
        "Use a disposable MySQL schema. Make a dump, restore into a different disposable schema, and compare key table counts and a representative query. Record the time and which data was restored.",
        ("What is the abbreviation for tolerable data loss measured in time?", "RPO"),
        ("What is the abbreviation for the target time to restore service?", "RTO"),
    ),
    (
        "Incident triage and handoff", "Operations",
        "Communicate impact and preserve an evidence trail during an incident.",
        "Record the start time, user impact, and scope. Gather recent changes and observations. Stabilize the service, verify recovery, and document what remains unknown. A handoff should tell the next operator the current state, where to look, and when to escalate.",
        "Write a status update for a local service failure. Include impact, what you verified, immediate mitigation, a timestamp for the next update, and the owner of the next action.",
        ("Which comes first in triage: identifying user impact or writing the final root-cause report? Answer impact or report.", "impact"),
        ("Which comes first during an outage: a safe immediate mitigation or the complete postmortem? Answer mitigation or postmortem.", "mitigation"),
    ),
    (
        "Capstone: operate Learning Playground", "Operations",
        "Demonstrate monitoring, diagnosis, recovery, and documentation in one lab.",
        "Use the existing web app, FastAPI API, and a disposable MySQL database. Map the request path. Test dependency failure, document observations before restarting, and verify recovered behavior with a real assessment request and a read-back.",
        "Demo the healthy app, stop only a dedicated local test dependency, and isolate the failure using curl, logs, and listener checks. Restore it, then show a successful browser submission and a short incident report. Include a backup restore and Git commit as evidence.",
        ("An outage ends when one endpoint is healthy. What should you do next: verify a user workflow or assume recovery? Answer verify or assume.", "verify"),
        ("For restoration practice, should you restore into a production or disposable database? Answer production or disposable.", "disposable"),
    ),
]


def _lesson(day, entry):
    title, track, objective, reading, lab, practice, review = entry
    return {
        "title": f"Day {day} · {title}",
        "track": track,
        "objective": objective,
        "link": None,
        "reading": reading,
        "lab": lab,
        "answer_kind": "text",
        "practice": [(practice[0], practice[1], f"Expected answer: {practice[1]}")],
        "review": [(review[0], review[1], f"Expected answer: {review[1]}")],
    }


TECH_OPS_LESSONS = {f"tech-ops-{day:02d}": _lesson(day, entry) for day, entry in enumerate(DAYS, 1)}
