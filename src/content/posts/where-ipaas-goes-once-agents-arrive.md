---
title: "Where iPaaS goes once agents arrive"
description: "iPaaS may have reached the stage in its lifecycle, when it will be decided whether it stays a standalone market or whether it's time to make room for the younger generation of solutions led by AI agents and their needs."
type: "Analyst note"
track: "Market analysis"
pubDatetime: 2026-12-04T12:00:00+01:00
tags: ["iPaaS", "BOAT", "Integration"]
linkedin: "https://www.linkedin.com/pulse/where-ipaas-goes-once-agents-arrive-przemek-kulik-g5lxf/"
pdf: "/pdf/where-ipaas-goes-once-agents-arrive.pdf"
---

The wheel of life in technology is going to spin again, and the one that emerged as the product category last time may share the fate of markets it replaced or subsumed. iPaaS may have reached the stage in its lifecycle, when it will be decided whether it stays a standalone market or whether it's time to make room for the younger generation of solutions led by AI agents and their needs.

iPaaS emerged as a consequence of the growing adoption of SOA, combining the best practices of integration (in the form of ESB) with governance, and the rise of cloud computing ("as a Service"). Integration users required all those capabilities to be procured, deployed and managed as a single infrastructure. Back then, in 2011, Gartner defined iPaaS "as a suite of cloud services enabling development, execution and governance of integration flows connecting any combination of on-premises and cloud-based processes, services, applications and data within individual or across multiple organizations."[^1]

The combined area of broader integration and business process management has gone through a few evolutions already: from ESB and workflow solutions, through SOA and BPMS, integration-centric BPMS and human-centric BPMS augmented by business rules engines, to what we have today – iPaaS, encompassing application integration, messaging, B2B/EDI, MFT and BOAT comprising RPA, DPA and case management. Both feel the pressure of requirements coming from agentic AI.

Everyone – incumbent vendors, analysts, new market players – seems to be convinced that iPaaS needs to change or be replaced by something new. However, the picture doesn't look very clear when it comes to the future of iPaaS, as each of these groups is drawing it differently.

## New kids on the block

The need for orchestrating AI agents created a niche and an opportunity in the integration market, and so we have seen solutions like the following trying to address the orchestration needs on multiple levels:

- new market niches:
    - code-first AI frameworks designed for probabilistic execution—routing prompts, retrieving context (LlamaIndex), chaining tool calls (LangChain), or letting autonomous agents negotiate tasks (CrewAI),
    - data orchestrators / data factories like Airflow, Astronomer or Kestra orchestrating analytical pipelines, ETL, and batch workloads,
- new plays in existing markets:
    - direct iPaaS and/or BOAT competitors with players like:
        - n8n, threatening iPaaS in rapid AI agent prototyping due to its native LangChain nodes and fast visual feedback loop
        - Camunda, competing with BOAT using a cloud-native, developer-friendly BPMN/DMN workflow engine that orchestrates external microservices and polyglot workers

From my conversations, it seems clients' budgets are shifting from "integration" or "automation" to "AI" and many startups would like to get a piece of it.

## Existing solutions

Incumbent vendors realize the threat from the new players and the opportunity in the market and are adding features to their products. Features like AI augmentation to help users operate the platform, generate documentation, etc., as well as support for AI-related standards like MCP and A2A are becoming table stakes. Gartner's MQ for iPaaS shows that:

- maturity of AI support in iPaaS is uneven
- some vendors are lagging in rolling out agentic AI features
- some vendors show incomplete AI feature scope across personas & domains

Gartner also emphasizes the market-wide requirement for a governance and control layer for AI-ready integration.[^2]

## iPaaS, BOAT, Adaptive Process Orchestration, AppGen ...

AI and AI agents have changed the way software is built and used, and analyst firms like Gartner and Forrester already included requirements coming from this in their market and product evaluations. However, even they don't seem to be convinced about where the future lies for each of these categories. For example:

- Gartner MQ for iPaaS[^2]:
    - includes the definition of a "multistep process" as "the ability to implement multistep processes between applications, agents, services and data sources" - notice the agents
    - lists "support for emerging AI protocols like Model Context Protocol (MCP) and Agent2Agent (A2A)" among common features
- Gartner MQ for BOAT (Business Orchestration and Automation Technologies)[^3]:
    - defines BOAT as a platform for "process orchestration, connectivity and agentic features to enable enterprisewide automation"
    - further explains BOAT as a platform which "must provide native capabilities for AI agents’ orchestration and governance and multiagent coordination"
    - lists "AI agent orchestration, governance, life cycle management and multiagent coordination", "Agent interoperability (e.g., MCP, A2A)" and "Agent and tool registry, RAG" as mandatory features
    - predicts that by 2030, "70% of enterprises will pivot to a consolidated automation platform that orchestrates business processes, AI agents, bots, APIs and human actions, up from 10% today."
- Forrester's David Mooter and colleagues predict that iPaaS may cease to exist as a category in five years and give way to a new category of AppGen platforms. iPaaS will not disappear completely but will become a capability of AppGen platforms.[^4]
- In a different research note, Forrester predicts the emergence of a new market category called "adaptive process orchestration", combining not only the capabilities of process automation solutions such as RPA or DPA, but also integration, with the new support for building AI agents.[^5]

Analyst predictions gravitate towards process automation solutions including iPaaS as a capability of a bigger platform. This could be interesting as only seven vendors play a role in both markets and product decisions made by the vendors outside these seven may determine the direction in which the markets go.[^2][^3]

## The future of iPaaS

iPaaS will not die. It will not become less important than it is now. As a matter of fact, it may become more important in the age of AI. However, it is likely it will lose its prominent position as a "top" market. Just like ESB from the past became a capability of today's iPaaS, iPaaS may become a capability of a platform category that will emerge from or replace BOAT (Business Orchestration and Automation Technologies) or APO (Adaptive Process Orchestration).

Keep an eye on vendors from one market reaching out to the other and on the evolution of these markets as analysts see them.

[^1]: Massimo Pezzini, Benoit J. Lheureux, "Integration Platform as a Service: Moving Integration to the Cloud", 7 March 2011, https://public.dhe.ibm.com/software/integration/cast-iron-cloud/Gartner-cloud.pdf

[^2]: Andrew Humphreys, Keith Guttridge, Allan Wilkins,  Shrey Pasricha, "Magic Quadrant for Integration Platform as a Service", 16 March 2026, https://www.gartner.com/en/documents/7591233 (behind a paywall, with reprints available on some vendor sites)

[^3]: Saikat Ray, Arthur Villa, Sachin Joshi, Adam Briggs, Tushar Srivastava, Mike Warren, "Gartner Magic Quadrant for Business Orchestration and Automation Technologies", 14 September 2026, https://www.gartner.com/en/documents/8381781 (behind a paywall, with reprints available on some vendor sites)

[^4]: David Mooter, "The Future Of iPaaS: Why The Product Category May Not Exist In Five Years", 7 February 2025, https://www.forrester.com/report/the-future-of-ipaas-why-the-product-category-may-not-exist-in-five-years/RES182035 (behind a paywall)

[^5]: Craig Le Clair, Bernhard Schaffrik, Renee Taylor-Huot, "Beyond RPA, DPA, And iPaaS — The Future Is Adaptive Process Orchestration", 25 March 2025, https://www.forrester.com/report/beyond-rpa-dpa-and-ipaas-the-future-is-adaptive-process-orchestration/RES182206
