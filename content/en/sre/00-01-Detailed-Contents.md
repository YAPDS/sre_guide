{
  "title": "Detailed contents",
  "heading": "Detailed contents",
  "slug": "table-of-contents",
  "weight": 1,
  "following": "00-02-foreword"
}

## [Foreword](00-02-Foreword.md)


## [Preface](00-03-Preface.md)

- [Conventions Used in This Book](00-03-Preface.md#section-2)
- [Using Code Examples](00-03-Preface.md#section-6)
- [Safari® Books Online](00-03-Preface.md#section-7)
- [How to Contact Us](00-03-Preface.md#section-9)
- [Acknowledgments](00-03-Preface.md#section-10)

## [Part I - Introduction](01-00-Part-I-Introduction.md)


## [1. Introduction](01-Introduction.md)

- [The Sysadmin Approach to Service Management](01-Introduction.md#section-1)
- [Google’s Approach to Service Management: Site Reliability Engineering](01-Introduction.md#section-2)
- [DevOps or SRE?](01-Introduction.md#section-3)
- [Tenets of SRE](01-Introduction.md#section-4)
- [The End of the Beginning](01-Introduction.md#section-13)

## [2. The Production Environment at Google, from the Viewpoint of an SRE](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md)

- [Hardware](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md#section-1)
- [System Software That "Organizes" the Hardware](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md#section-2)
- [Other System Software](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md#section-6)
- [Our Software Infrastructure](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md#section-9)
- [Our Development Environment](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md#section-10)
- [Shakespeare: A Sample Service](02-The-Production-Environment-at-Google-from-the-Viewpoint-of-an-SRE.md#section-11)

## [Part II - Principles](03-00-Part-II-Principles.md)


## [3. Embracing Risk](03-Embracing-Risk.md)

- [Managing Risk](03-Embracing-Risk.md#section-1)
- [Measuring Service Risk](03-Embracing-Risk.md#section-2)
- [Risk Tolerance of Services](03-Embracing-Risk.md#section-5)
- [Motivation for Error Budgets14](03-Embracing-Risk.md#section-16)

## [4. Service Level Objectives](04-Service-Level-Objectives.md)

- [Service Level Terminology](04-Service-Level-Objectives.md#section-1)
- [Indicators in Practice](04-Service-Level-Objectives.md#section-6)
- [Objectives in Practice](04-Service-Level-Objectives.md#section-12)
- [Agreements in Practice](04-Service-Level-Objectives.md#section-17)

## [5. Eliminating Toil](05-Eliminating-Toil.md)

- [Why Less Toil Is Better](05-Eliminating-Toil.md#section-2)
- [What Qualifies as Engineering?](05-Eliminating-Toil.md#section-4)
- [Is Toil Always Bad?](05-Eliminating-Toil.md#section-5)
- [Conclusion](05-Eliminating-Toil.md#section-6)

## [6. Monitoring Distributed Systems](06-Monitoring-Distributed-Systems.md)

- [Definitions](06-Monitoring-Distributed-Systems.md#section-1)
- [Why Monitor?](06-Monitoring-Distributed-Systems.md#section-2)
- [Setting Reasonable Expectations for Monitoring](06-Monitoring-Distributed-Systems.md#section-3)
- [Symptoms Versus Causes](06-Monitoring-Distributed-Systems.md#section-4)
- [Black-Box Versus White-Box](06-Monitoring-Distributed-Systems.md#section-5)
- [The Four Golden Signals](06-Monitoring-Distributed-Systems.md#section-6)
- [Worrying About Your Tail (or, Instrumentation and Performance)](06-Monitoring-Distributed-Systems.md#section-7)
- [Choosing an Appropriate Resolution for Measurements](06-Monitoring-Distributed-Systems.md#section-8)
- [As Simple as Possible, No Simpler](06-Monitoring-Distributed-Systems.md#section-9)
- [Tying These Principles Together](06-Monitoring-Distributed-Systems.md#section-10)
- [Monitoring for the Long Term](06-Monitoring-Distributed-Systems.md#section-11)
- [Conclusion](06-Monitoring-Distributed-Systems.md#section-15)

## [7. The Evolution of Automation at Google](07-The-Evolution-of-Automation-at-Google.md)

- [The Value of Automation](07-The-Evolution-of-Automation-at-Google.md#section-1)
- [The Value for Google SRE](07-The-Evolution-of-Automation-at-Google.md#section-7)
- [The Use Cases for Automation](07-The-Evolution-of-Automation-at-Google.md#section-8)
- [Automate Yourself Out of a Job: Automate ALL the Things!](07-The-Evolution-of-Automation-at-Google.md#section-11)
- [Soothing the Pain: Applying Automation to Cluster Turnups](07-The-Evolution-of-Automation-at-Google.md#section-12)
- [Borg: Birth of the Warehouse-Scale Computer](07-The-Evolution-of-Automation-at-Google.md#section-17)
- [Reliability Is the Fundamental Feature](07-The-Evolution-of-Automation-at-Google.md#section-18)
- [Recommendations](07-The-Evolution-of-Automation-at-Google.md#section-19)

## [8. Release Engineering](08-Release-Engineering.md)

- [The Role of a Release Engineer](08-Release-Engineering.md#section-1)
- [Philosophy](08-Release-Engineering.md#section-2)
- [Continuous Build and Deployment](08-Release-Engineering.md#section-7)
- [Configuration Management](08-Release-Engineering.md#section-14)
- [Conclusions](08-Release-Engineering.md#section-15)

## [9. Simplicity](09-Simplicity.md)

- [System Stability Versus Agility](09-Simplicity.md#section-1)
- [The Virtue of Boring](09-Simplicity.md#section-2)
- [I Won’t Give Up My Code!](09-Simplicity.md#section-3)
- [The "Negative Lines of Code" Metric](09-Simplicity.md#section-4)
- [Minimal APIs](09-Simplicity.md#section-5)
- [Modularity](09-Simplicity.md#section-6)
- [Release Simplicity](09-Simplicity.md#section-7)
- [A Simple Conclusion](09-Simplicity.md#section-8)

## [Part III - Practices](10-00-Part-III-Practices.md)


## [10. Practical Alerting](10-Practical-Alerting-from-Time-Series-Data.md)

- [Instrumentation of Applications](10-Practical-Alerting-from-Time-Series-Data.md#section-3)
- [Collection of Exported Data](10-Practical-Alerting-from-Time-Series-Data.md#section-5)
- [Storage in the Time-Series Arena](10-Practical-Alerting-from-Time-Series-Data.md#section-6)
- [Rule Evaluation](10-Practical-Alerting-from-Time-Series-Data.md#section-8)
- [Alerting](10-Practical-Alerting-from-Time-Series-Data.md#section-13)
- [Sharding the Monitoring Topology](10-Practical-Alerting-from-Time-Series-Data.md#section-14)
- [Black-Box Monitoring](10-Practical-Alerting-from-Time-Series-Data.md#section-15)
- [Maintaining the Configuration](10-Practical-Alerting-from-Time-Series-Data.md#section-16)
- [Ten Years On…](10-Practical-Alerting-from-Time-Series-Data.md#section-17)

## [11. Being On-Call](11-Being-On-Call.md)

- [Life of an On-Call Engineer](11-Being-On-Call.md#section-2)
- [Balanced On-Call](11-Being-On-Call.md#section-3)
- [Feeling Safe](11-Being-On-Call.md#section-7)
- [Avoiding Inappropriate Operational Load](11-Being-On-Call.md#section-8)
- [Conclusions](11-Being-On-Call.md#section-11)

## [12. Effective Troubleshooting](12-Effective-Troubleshooting.md)

- [Theory](12-Effective-Troubleshooting.md#section-1)
- [In Practice](12-Effective-Troubleshooting.md#section-3)
- [Negative Results Are Magic](12-Effective-Troubleshooting.md#section-17)
- [Case Study](12-Effective-Troubleshooting.md#section-19)
- [Making Troubleshooting Easier](12-Effective-Troubleshooting.md#section-20)
- [Conclusion](12-Effective-Troubleshooting.md#section-21)

## [13. Emergency Response](13-Emergency-Response.md)

- [What to Do When Systems Break](13-Emergency-Response.md#section-1)
- [Test-Induced Emergency](13-Emergency-Response.md#section-2)
- [Details](13-Emergency-Response.md#section-3)
- [Response](13-Emergency-Response.md#section-4)
- [Findings](13-Emergency-Response.md#section-5)
- [Change-Induced Emergency](13-Emergency-Response.md#section-8)
- [Details](13-Emergency-Response.md#section-9)
- [Response](13-Emergency-Response.md#section-10)
- [Findings](13-Emergency-Response.md#section-11)
- [Process-Induced Emergency](13-Emergency-Response.md#section-14)
- [Details](13-Emergency-Response.md#section-15)
- [Response](13-Emergency-Response.md#section-16)
- [Findings](13-Emergency-Response.md#section-17)
- [All Problems Have Solutions](13-Emergency-Response.md#section-20)
- [Learn from the Past. Don’t Repeat It.](13-Emergency-Response.md#section-21)
- [Keep a History of Outages](13-Emergency-Response.md#section-22)
- [Ask the Big, Even Improbable, Questions: What If…?](13-Emergency-Response.md#section-23)
- [Encourage Proactive Testing](13-Emergency-Response.md#section-24)
- [Conclusion](13-Emergency-Response.md#section-25)

## [14. Managing Incidents](14-Managing-Incidents.md)

- [The Anatomy of an Unmanaged Incident](14-Managing-Incidents.md#section-2)
- [Elements of Incident Management Process](14-Managing-Incidents.md#section-6)
- [A Managed Incident](14-Managing-Incidents.md#section-11)
- [When to Declare an Incident](14-Managing-Incidents.md#section-12)
- [In Summary](14-Managing-Incidents.md#section-13)

## [15. Postmortem Culture: Learning from Failure](15-Postmortem-Culture-Learning-from-Failure.md)

- [Collaborate and Share Knowledge](15-Postmortem-Culture-Learning-from-Failure.md#section-3)
- [Introducing a Postmortem Culture](15-Postmortem-Culture-Learning-from-Failure.md#section-5)
- [Conclusion and Ongoing Improvements](15-Postmortem-Culture-Learning-from-Failure.md#section-8)

## [16. Tracking Outages](16-Tracking-Outages.md)

- [Escalator](16-Tracking-Outages.md#section-1)
- [Outalator](16-Tracking-Outages.md#section-2)

## [17. Testing for Reliability](17-Testing-for-Reliability.md)

- [Creating a Test and Build Environment](17-Testing-for-Reliability.md#section-12)
- [Testing at Scale](17-Testing-for-Reliability.md#section-13)
- [Conclusion](17-Testing-for-Reliability.md#section-26)

## [18. Software Engineering in SRE](18-Software-Engineering-in-SRE.md)

- [Auxon Case Study: Project Background and Problem Space](18-Software-Engineering-in-SRE.md#section-2)
- [Intent-Based Capacity Planning](18-Software-Engineering-in-SRE.md#section-7)
- [Fostering Software Engineering in SRE](18-Software-Engineering-in-SRE.md#section-21)
- [Conclusions](18-Software-Engineering-in-SRE.md#section-24)

## [19. Load Balancing at the Frontend](19-Load-Balancing-at-the-Frontend.md)

- [Power Isn’t the Answer](19-Load-Balancing-at-the-Frontend.md#section-1)
- [Load Balancing Using DNS](19-Load-Balancing-at-the-Frontend.md#section-2)
- [Load Balancing at the Virtual IP Address](19-Load-Balancing-at-the-Frontend.md#section-3)

## [20. Load Balancing in the Datacenter](20-Load-Balancing-in-the-Datacenter.md)

- [The Ideal Case](20-Load-Balancing-in-the-Datacenter.md#section-1)
- [Identifying Bad Tasks: Flow Control and Lame Ducks](20-Load-Balancing-in-the-Datacenter.md#section-2)
- [Limiting the Connections Pool with Subsetting](20-Load-Balancing-in-the-Datacenter.md#section-5)
- [Load Balancing Policies](20-Load-Balancing-in-the-Datacenter.md#section-9)

## [21. Handling Overload](21-Handling-Overload.md)

- [The Pitfalls of "Queries per Second"](21-Handling-Overload.md#section-1)
- [Per-Customer Limits](21-Handling-Overload.md#section-2)
- [Client-Side Throttling](21-Handling-Overload.md#section-3)
- [Criticality](21-Handling-Overload.md#section-5)
- [Utilization Signals](21-Handling-Overload.md#section-6)
- [Handling Overload Errors](21-Handling-Overload.md#section-7)
- [Load from Connections](21-Handling-Overload.md#section-9)
- [Conclusions](21-Handling-Overload.md#section-10)

## [22. Addressing Cascading Failures](22-Addressing-Cascading-Failures.md)

- [Preventing Server Overload](22-Addressing-Cascading-Failures.md#section-10)
- [Slow Startup and Cold Caching](22-Addressing-Cascading-Failures.md#section-20)
- [Triggering Conditions for Cascading Failures](22-Addressing-Cascading-Failures.md#section-22)
- [Testing for Cascading Failures](22-Addressing-Cascading-Failures.md#section-30)
- [Immediate Steps to Address Cascading Failures](22-Addressing-Cascading-Failures.md#section-34)
- [Closing Remarks](22-Addressing-Cascading-Failures.md#section-43)

## [23. Managing Critical State: Distributed Consensus for Reliability](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md)

- [How Distributed Consensus Works](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md#section-6)
- [System Architecture Patterns for Distributed Consensus](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md#section-8)
- [Distributed Consensus Performance](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md#section-14)
- [Deploying Distributed Consensus-Based Systems](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md#section-23)
- [Monitoring Distributed Consensus Systems](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md#section-28)
- [Conclusion](23-Managing-Critical-State-Distributed-Consensus-for-Reliability.md#section-29)

## [24. Distributed Periodic Scheduling with Cron](24-Distributed-Periodic-Scheduling-with-Cron.md)

- [Cron Jobs and Idempotency](24-Distributed-Periodic-Scheduling-with-Cron.md#section-4)
- [Cron at Large Scale](24-Distributed-Periodic-Scheduling-with-Cron.md#section-5)
- [Building Cron at Google](24-Distributed-Periodic-Scheduling-with-Cron.md#section-8)
- [Summary](24-Distributed-Periodic-Scheduling-with-Cron.md#section-17)

## [25. Data Processing Pipelines](25-Data-Processing-Pipelines.md)

- [Origin of the Pipeline Design Pattern](25-Data-Processing-Pipelines.md#section-1)
- [Initial Effect of Big Data on the Simple Pipeline Pattern](25-Data-Processing-Pipelines.md#section-2)
- [Challenges with the Periodic Pipeline Pattern](25-Data-Processing-Pipelines.md#section-3)
- [Trouble Caused By Uneven Work Distribution](25-Data-Processing-Pipelines.md#section-4)
- [Drawbacks of Periodic Pipelines in Distributed Environments](25-Data-Processing-Pipelines.md#section-5)
- [Introduction to Google Workflow](25-Data-Processing-Pipelines.md#section-9)
- [Stages of Execution in Workflow](25-Data-Processing-Pipelines.md#section-11)
- [Ensuring Business Continuity](25-Data-Processing-Pipelines.md#section-13)
- [Summary and Concluding Remarks](25-Data-Processing-Pipelines.md#section-14)

## [26. Data Integrity: What You Read Is What You Wrote](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md)

- [Data Integrity’s Strict Requirements](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md#section-1)
- [Google SRE Objectives in Maintaining Data Integrity and Availability](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md#section-5)
- [How Google SRE Faces the Challenges of Data Integrity](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md#section-12)
- [Case Studies](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md#section-22)
- [General Principles of SRE as Applied to Data Integrity](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md#section-34)
- [Conclusion](26-Data-Integrity-What-You-Read-Is-What-You-Wrote.md#section-40)

## [27. Reliable Product Launches at Scale](27-Reliable-Product-Launches-at-Scale.md)

- [Santa was coming.](27-Reliable-Product-Launches-at-Scale.md#section-2)
- [Launch Coordination Engineering](27-Reliable-Product-Launches-at-Scale.md#section-3)
- [Setting Up a Launch Process](27-Reliable-Product-Launches-at-Scale.md#section-5)
- [Developing a Launch Checklist](27-Reliable-Product-Launches-at-Scale.md#section-9)
- [Selected Techniques for Reliable Launches](27-Reliable-Product-Launches-at-Scale.md#section-32)
- [Development of LCE](27-Reliable-Product-Launches-at-Scale.md#section-37)
- [Conclusion](27-Reliable-Product-Launches-at-Scale.md#section-43)

## [Part IV - Management](28-00-Part-IV-Management.md)


## [28. Accelerating SREs to On-Call and Beyond](28-Accelerating-SREs-to-On-Call-and-Beyond.md)

- [You’ve Hired Your Next SRE(s), Now What?](28-Accelerating-SREs-to-On-Call-and-Beyond.md#section-1)
- [Initial Learning Experiences: The Case for Structure Over Chaos](28-Accelerating-SREs-to-On-Call-and-Beyond.md#section-2)
- [Creating Stellar Reverse Engineers and Improvisational Thinkers](28-Accelerating-SREs-to-On-Call-and-Beyond.md#section-5)
- [Five Practices for Aspiring On-Callers](28-Accelerating-SREs-to-On-Call-and-Beyond.md#section-10)
- [On-Call and Beyond: Rites of Passage, and Practicing Continuing Education](28-Accelerating-SREs-to-On-Call-and-Beyond.md#section-17)
- [Closing Thoughts](28-Accelerating-SREs-to-On-Call-and-Beyond.md#section-18)

## [29. Dealing with Interrupts](29-Dealing-with-Interrupts.md)

- [Managing Operational Load](29-Dealing-with-Interrupts.md#section-1)
- [Factors in Determining How Interrupts Are Handled](29-Dealing-with-Interrupts.md#section-2)
- [Imperfect Machines](29-Dealing-with-Interrupts.md#section-3)

## [30. Embedding an SRE to Recover from Operational Overload](30-Embedding-an-SRE-to-Recover-from-Operational-Overload.md)

- [Phase 1: Learn the Service and Get Context](30-Embedding-an-SRE-to-Recover-from-Operational-Overload.md#section-1)
- [Phase 2: Sharing Context](30-Embedding-an-SRE-to-Recover-from-Operational-Overload.md#section-5)
- [Phase 3: Driving Change](30-Embedding-an-SRE-to-Recover-from-Operational-Overload.md#section-8)
- [Conclusion](30-Embedding-an-SRE-to-Recover-from-Operational-Overload.md#section-14)

## [31. Communication and Collaboration in SRE](31-Communication-and-Collaboration-in-SRE.md)

- [Communications: Production Meetings](31-Communication-and-Collaboration-in-SRE.md#section-1)
- [Collaboration within SRE](31-Communication-and-Collaboration-in-SRE.md#section-4)
- [Case Study of Collaboration in SRE: Viceroy](31-Communication-and-Collaboration-in-SRE.md#section-7)
- [Collaboration Outside SRE](31-Communication-and-Collaboration-in-SRE.md#section-11)
- [Case Study: Migrating DFP to F1](31-Communication-and-Collaboration-in-SRE.md#section-12)
- [Conclusion](31-Communication-and-Collaboration-in-SRE.md#section-13)

## [32. The Evolving SRE Engagement Model](32-The-Evolving-SRE-Engagement-Model.md)

- [SRE Engagement: What, How, and Why](32-The-Evolving-SRE-Engagement-Model.md#section-1)
- [The PRR Model](32-The-Evolving-SRE-Engagement-Model.md#section-2)
- [The SRE Engagement Model](32-The-Evolving-SRE-Engagement-Model.md#section-3)
- [Production Readiness Reviews: Simple PRR Model](32-The-Evolving-SRE-Engagement-Model.md#section-7)
- [Evolving the Simple PRR Model: Early Engagement](32-The-Evolving-SRE-Engagement-Model.md#section-15)
- [Evolving Services Development: Frameworks and SRE Platform](32-The-Evolving-SRE-Engagement-Model.md#section-23)
- [Conclusion](32-The-Evolving-SRE-Engagement-Model.md#section-32)

## [Part V - Conclusions](33-00-Part-V-Conclusions.md)


## [33. Lessons Learned from Other Industries](33-Lessons-Learned-from-Other-Industries.md)

- [Meet Our Industry Veterans](33-Lessons-Learned-from-Other-Industries.md#section-1)
- [Preparedness and Disaster Testing](33-Lessons-Learned-from-Other-Industries.md#section-2)
- [Postmortem Culture](33-Lessons-Learned-from-Other-Industries.md#section-10)
- [Automating Away Repetitive Work and Operational Overhead](33-Lessons-Learned-from-Other-Industries.md#section-11)
- [Structured and Rational Decision Making](33-Lessons-Learned-from-Other-Industries.md#section-12)
- [Conclusions](33-Lessons-Learned-from-Other-Industries.md#section-13)

## [34. Conclusion](34-Conclusion.md)


## [Appendix A. Availability Table](35-A-Availability-Table.md)


## [Appendix B. A Collection of Best Practices for Production Services](35-B-A-Collection-of-Best-Practices-for-Production-Services.md)

- [Fail Sanely](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-1)
- [Progressive Rollouts](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-3)
- [Define SLOs Like a User](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-4)
- [Error Budgets](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-6)
- [Monitoring](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-7)
- [Postmortems](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-8)
- [Capacity Planning](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-9)
- [Overloads and Failure](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-10)
- [SRE Teams](35-B-A-Collection-of-Best-Practices-for-Production-Services.md#section-11)

## [Appendix C. Example Incident State Document](35-C-Example-Incident-State-Document.md)


## [Appendix D. Example Postmortem](35-D-Example-Postmortem.md)


## [Appendix E. Launch Coordination Checklist](35-E-Launch-Coordination-Checklist.md)


## [Appendix F. Example Production Meeting Minutes](35-F-Example-Production-Meeting-Minutes.md)


## [Bibliography](36-Bibliography.md)
