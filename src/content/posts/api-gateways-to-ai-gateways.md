---
title: "How API gateways are turning into AI gateways"
description: "API gateways are turning into AI gateways, and they should. There are many similarities between how AI services are managed and how APIs are managed."
type: "Point of view"
track: "Market analysis"
pubDatetime: 2026-11-27T12:00:00+01:00
tags: ["API management", "AI gateways", "MCP"]
linkedin: "https://www.linkedin.com/pulse/how-api-gateways-turning-ai-przemek-kulik-ukmgf/"
pdf: "/pdf/api-gateways-to-ai-gateways.pdf"
---

API gateways are turning into AI gateways, and they should. There are similarities in the markets and use cases and both providers and users seem to want the same, or at least a similar thing.

Could API gateways stay what they are? Yes, they could. Whether they survive against those which add AI gateway features or against those which start as AI gateways and later add support for APIs is an open question. The consolidation we've seen in the API management market after microgateways appeared and were later subsumed by API gateways, makes me believe that API gateways and AI gateways should and will become one. However, if the AI market goes into a direction requiring AI gateway features very different from what we know from API management, they may become separate.

## What API gateways are

Those of us who have been on the market long enough have seen API gateways emerge as the first thing in API Management when it evolved from SOA Governance and its poor support for runtime governance.

At the time everybody had their Jeff Bezos moment and understood APIs are here to stay, API gateways were a must and API Management market was blooming. API stopped being just a technical term and became a subject very well recognized in business conversations. Everybody was talking about API Economy, API Monetization or other terms that carried the same meaning.

Organizations needed to control the use of 3rd party APIs, not only to prevent the proverbial 7-figure invoice from Google from coming when some developer happily played around with Google Maps API without any concern for the cost, but they also needed to properly manage the 3rd party APIs their business might have depended on. If an online shop depends on someone's shipping API, it may impact their top line very quickly when the API is not reachable and they can't send goods to their customers. On the other side, businesses had to make sure their own APIs are protected, secure and available to their partners.

## How organizations use API gateways

There are many usage patterns for API gateway technology. When it comes to API gateway technology, we can categorize its use the following way:

- internal API management - organizations employ API gateways to control and govern the use of their internal APIs across their own teams,
- external / public API management - Businesses use API gateways to (i) secure and control how their APIs are used by others and (ii) control how their teams use 3rd party APIs.

## How is AI used

There are many similarities between how APIs are managed and used with how AI is managed and used. It may seem like AI has been with us for a long time but the AI market is still young. And in this young market, the prevailing use cases are those where businesses consume AI in the form of plain LLM access or access to some services via newly emerging standards like MCP. Just like it was in the early API Management markets, where first use cases revolved around using existing APIs.

So, how is AI being used today and what needs does it reveal on the side of organizations using AI.

- direct LLM use - there are many vendors offering access directly to the LLM via APIs and new ones enter this market every now and then. Each of these vendors offers multiple LLMs to choose from and it is not unusual for businesses to use more than one. 
- access to systems for AI agents or agentic frameworks - as businesses start using and building their own AI agents and agentic workflows, enterprise software vendors who supply commonly used solutions like CRM, ERP, project management, design, SDLC and many more, respond with releasing MCP servers for their products to help with that. 
- agent to agent communications - as organization build more AI agents, they find themselves in situations where one agent would benefit from working with another agent.

## What do organizations using AI need in these situations

- direct LLM use - A common use case here is the good old, and known from API Management, cost optimization use case i.e. how do we use the LLMs efficiently and not overpay for them. We could copy and paste here the API Economy story with Google Maps API and swap it with Claude Code, OpenAI Codex or similar solution. API Economy becomes Tokenomic aka Token Economy - same use case but now we're counting AI tokens instead of API transactions. Not surprisingly, businesses look at the same techniques they used before with APIs. For example: caching of responses, falling back to a cheaper model for simpler tasks or simply using quotas to limit the use etc.
- access to systems via MCP - not surprisingly, the common question here is who gets access to the MCP, and what level of access. Is it a piece of software, an AI agent or a human being. And if it's all of the above, how do we know who actually accessed the MCP and if it wasn't a human, who authorized it and was it used according to what was authorized. Surely, auditors would love to ask these questions and more.
- agent to agent communications - there's already a standard for it - A2A - and the use case is very similar to one we saw microgateways and service meshes trying to address for east-to-west API traffic. Businesses building multiple AI agents and orchestrating them, want to make sure agents can find each other and cooperate.

## Who or what can address it

The API Management and API gateway parallels here were not accidental. There are so many similarities between how AI services are served and used with how APIs are served and used, that it's not surprising to see their consumers turn to the solution they know. They know and like how API gateways solve their API needs, and they expect the API gateway vendors to address their AI needs, too. With that, they won't need to learn new technology to address their new needs. Cognitive load on dev and ops teams has been a topic for many years and both users and providers of technology understand it.

On the other side, API gateway vendors recognize the market opportunity. API gateways as we know them have become a commodity and it's difficult to differentiate positively based on their features alone. These vendors are experts in something the new market at the peak of the hype cycle needs. No wonder many of them add AI gateway (LLM access and routing) and MCP gateway (MCP access and privileges) layer to their existing API gateway stacks, capitalizing on years of investment and expertise in this area.

Just like API gateways were the first to emerge in early API Management market, AI gateways are one of the first solutions showing up now, in the AI solutions market. There are independent solutions in both the MCP gateway and AI gateway areas. Markets hate vacuum and this niche was filled quickly. Whether they survive as standalone vendors remains to be seen. All markets, sooner or later, go through a consolidation phase, and the same will happen here like it did in API Management.

## API gateway vendors and AI users want the same

Organizations using AI want to be able to govern their use of it. API gateway vendors want to remain relevant in the market by showing that covering AI gateway needs is something natural for them. They want the same thing and this thing is one gateway technology covering API and AI use cases. This will further expand to API Management. Forrester's David Mooter has already written in one of his articles[^1], that he's inclined to rename the market to "API and AI Management".

[^1]: David Mooter, "Why MuleSoft, Not Agentforce, Is Salesforce's Most Strategic AI Asset", Forrester blog, 14 Oct 2026, https://www.forrester.com/blogs/why-mulesoft-not-agentforce-is-salesforces-most-strategic-ai-asset/
