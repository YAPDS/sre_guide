{
  "title": "Appendix E. Launch Coordination Checklist",
  "heading": "Appendix E. Launch Coordination Checklist",
  "slug": "launch-checklist",
  "weight": 47,
  "source": "https://sre.google/sre-book/launch-checklist/",
  "license": "CC BY-NC-ND 4.0",
  "previous": "35-d-example-postmortem",
  "following": "35-f-example-production-meeting-minutes"
}

<a id="appendix_launch-checklist"></a>

This is Google’s original Launch Coordination Checklist, circa 2005, slightly abridged for brevity:

<strong>Architecture</strong>

- Architecture sketch, types of servers, types of requests from clients
- Programmatic client requests

<strong>Machines and datacenters</strong>

- Machines and bandwidth, datacenters, N+2 redundancy, network QoS
- New domain names, DNS load balancing

<strong>Volume estimates, capacity, and performance</strong>

- HTTP traffic and bandwidth estimates, launch “spike,” traffic mix, 6 months out
- Load test, end-to-end test, capacity per datacenter at max latency
- Impact on other services we care most about
- Storage capacity

<strong>System reliability and failover</strong>

- <strong>What happens when:</strong> 

  - Machine dies, rack fails, or cluster goes offline
  - Network fails between two datacenters

- <strong>For each type of server that talks to other servers (its backends):</strong> 

  - How to detect when backends die, and what to do when they die
  - How to terminate or restart without affecting clients or users
  - Load balancing, rate-limiting, timeout, retry and error handling behavior
- Data backup/restore, disaster recovery

<strong>Monitoring and server management</strong>

- Monitoring internal state, monitoring end-to-end behavior, managing alerts
- Monitoring the monitoring
- Financially important alerts and logs
- Tips for running servers within cluster environment
- Don’t crash mail servers by sending yourself email alerts in your own server code

<strong>Security</strong>

- Security design review, security code audit, spam risk, authentication, SSL
- Prelaunch visibility/access control, various types of blacklists

<strong>Automation and manual tasks</strong>

- Methods and change control to update servers, data, and configs
- Release process, repeatable builds, canaries under live traffic, staged rollouts

<strong>Growth issues</strong>

- Spare capacity, 10x growth, growth alerts
- Scalability bottlenecks, linear scaling, scaling with hardware, changes needed
- Caching, data sharding/resharding

<strong>External dependencies</strong>

- Third-party systems, monitoring, networking, traffic volume, launch spikes
- Graceful degradation, how to avoid accidentally overrunning third-party services
- Playing nice with syndicated partners, mail systems, services within Google

<strong>Schedule and rollout planning</strong>

- Hard deadlines, external events, Mondays or Fridays
- Standard operating procedures for this service, for other services

---

[Source · Google SRE, Appendix E. Launch Coordination Checklist](https://sre.google/sre-book/launch-checklist/)

Copyright © 2017 Google, Inc. Published by O'Reilly Media, Inc. Licensed under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/)
