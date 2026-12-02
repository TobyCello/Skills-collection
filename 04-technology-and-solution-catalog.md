# Technology and market-solution catalog

Use this catalog in two ways:
- **Step 4 sweep:** "where would this family change a decision here?"
- **Lens L4 reference:** methods, data needs and readiness for each family.

**Planning priors are starting points only.**
- They tell you whether an idea is worth researching.
- An initiative sized on priors alone is graded hypothesis.
- Replace priors with sourced evidence (lens L6) before an initiative counts as partial or priced.
- Readiness labels: Proven at scale / Proven elsewhere / Pilot / Emerging.

Solution categories are generic. Keep any vendor names in the research log only.

---

## 1. Demand forecasting and sensing

- **Decides:** how much will be needed, where and when; it feeds pricing, replenishment, capacity, labour and cash planning.
- **Uses:**
  - Price/margin-led: price-aware demand.
  - Distribution-led: per site, per customer and per route replenishment.
  - Asset-heavy: capacity and production planning.
- **Methods:**
  - Classical baselines: exponential smoothing, ARIMA.
  - Gradient-boosted trees with calendar, price, promotion and weather features.
  - Deep learning: sequence and attention models.
  - Hierarchical reconciliation, so totals equal the sum of parts.
  - Probabilistic forecasts (quantiles) for service-level decisions.
  - Intermittent-demand methods.
  - Short-term sensing from orders, telemetry and point-of-use signals.
- **Data:**
  - 2-3 years of transactions at the decision grain;
  - price and promotion history;
  - external drivers (weather, macro and sector indicators);
  - telemetry where available.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - demand-planning and integrated business-planning suites;
  - forecasting modules inside ERP and supply-chain platforms;
  - cloud machine-learning forecasting services;
  - in-house builds on a data platform.
- **Planning priors:**
  - forecast error down 10-40% (weighted absolute % error);
  - this translates to 5-20% less inventory at the same service level, or 1-3 points higher fill rate.

## 2. Price elasticity, willingness-to-pay and price optimisation

- **Decides:**
  - list and contract prices;
  - discount corridors and deal approvals;
  - renewal uplifts;
  - surcharges and fees;
  - markdowns.
- **Uses:**
  - Price/margin-led: core lever.
  - Distribution-led: cost-to-serve-based fees and tiers.
  - Asset-heavy: what to build and at what price; absorption pace.
- **Methods:**
  - Elasticity estimation:
    - hierarchical Bayesian models by segment;
    - double machine learning and other causal methods to separate price from demand shocks;
    - cross-price elasticity for substitutes and complements.
  - Win-probability models for business-to-business deals.
  - Conjoint and willingness-to-pay studies.
  - Constrained optimisation: margin, volume and price-change limits, fairness rules.
  - Controlled price tests.
- **Data:**
  - transaction-level prices including off-invoice items;
  - quotes, including wins and losses;
  - competitor and market indices;
  - cost to serve.
- **Readiness:** Proven at scale (business-to-consumer and business-to-business).
- **Market solutions:**
  - price-optimisation and price-management software;
  - configure-price-quote (CPQ) with deal guidance;
  - revenue-management systems;
  - rebate and incentive management.
- **Planning priors:**
  - price realisation +1-3% of addressable revenue;
  - discount leakage down 10-30% of the leakage pool;
  - margin-mix gain of 0.5-2 points on affected categories.
- **Note:** always state the volume-loss assumption, and check it against the break-even rule in `01-framing-and-baseline.md`.

## 3. Customer value: churn, lifetime value, propensity, next best action

- **Decides:**
  - which accounts to retain, grow or reprice;
  - what to offer next;
  - which service tier fits each customer.
- **Uses:**
  - retention;
  - cross-sell and upsell;
  - service-tier upgrades;
  - attach services (financing, maintenance, monitoring);
  - lifetime relationship (renewal, refinance, replacement).
- **Methods:**
  - churn classification and survival models;
  - lifetime-value models;
  - propensity and uplift models (who changes behaviour because of the action);
  - recommender systems;
  - contextual bandits for offer selection.
- **Data:** purchase history, interactions, service events, contract terms, firmographics or demographics, telemetry-based usage.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - CRM with embedded AI;
  - customer data platforms;
  - next-best-action and marketing-optimisation software;
  - in-house uplift models.
- **Planning priors:**
  - targeted churn down 10-20%;
  - cross-sell revenue +2-5% in targeted segments.
- **Convert revenue to EBITDA** at contribution margin.

## 4. Cost-to-serve analytics and granular profitability

- **Decides:**
  - which customers, orders, routes and products make or lose money;
  - minimum orders and fees;
  - coverage models.
- **Uses:** the Foundation row; it powers pricing, fees, routing and sales coverage.
- **Methods:**
  - activity-based costing at order-line grain;
  - allocation driven by operational data (stops, miles, picks, calls);
  - profitability segmentation;
  - anomaly flags for loss-making patterns.
- **Data:** orders, deliveries, routes, warehouse activity, service tickets, general-ledger cost pools.
- **Readiness:** Proven at scale. The analytics are mature; data integration is the effort.
- **Market solutions:**
  - profitability and cost-to-serve analytics tools;
  - modules in financial-planning suites;
  - in-house data products.
- **Planning priors:**
  - little direct value on its own;
  - it typically unlocks 0.5-1.5 points of margin through the levers it informs.
- **Sizing:** credit that value to the dependent initiatives, not to the foundation itself.

## 5. Routing, scheduling and network optimisation

- **Decides:**
  - stop sequence;
  - vehicle and driver assignment;
  - delivery windows;
  - depot-to-customer allocation;
  - network footprint.
- **Uses:** distribution-led core, field service and technician scheduling, inbound freight.
- **Methods:**
  - vehicle-routing solvers with time windows and capacities;
  - dynamic re-optimisation during the day;
  - mixed-integer programming for network design;
  - simulation of demand scenarios;
  - learning-augmented heuristics.
- **Data:** orders, geocoded addresses, travel times, vehicle and driver constraints, telematics.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - route-optimisation software;
  - transportation-management systems;
  - network-design tools;
  - field-service-management suites.
- **Planning priors:**
  - miles, fuel or driver hours down 5-15%;
  - network redesign cuts logistics cost 5-15%;
  - order consolidation and delivery-day optimisation cut stops 5-10%.

## 6. Inventory optimisation and replenishment (including managed and vendor-managed inventory)

- **Decides:**
  - stock levels and placement across echelons;
  - reorder points and quantities;
  - automatic replenishment at customer sites.
- **Uses:**
  - working capital and service level;
  - managed-inventory service offers, where the supplier runs the customer's stock.
- **Methods:**
  - multi-echelon inventory optimisation;
  - service-level-driven safety stock from probabilistic forecasts;
  - telemetry-triggered replenishment;
  - substitution logic;
  - slow-moving and obsolete inventory detection.
- **Data:** forecasts, lead times and their variability, inventory positions, customer-site levels.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - inventory-optimisation suites;
  - vendor-managed-inventory platforms;
  - telemetry-plus-replenishment services.
- **Planning priors:**
  - inventory down 10-25% at the same service level;
  - stockouts down 20-50%;
  - delivery cost on converted accounts down 10-30% when replenishment is telemetry-driven.

## 7. Procurement and sourcing analytics

- **Decides:**
  - supplier selection and allocation;
  - negotiation targets;
  - contract compliance;
  - sourcing location (which plant or supplier serves which demand).
- **Methods:**
  - spend classification (natural-language processing);
  - should-cost models;
  - supplier risk scoring;
  - optimisation of sourcing allocation;
  - generative-AI negotiation preparation;
  - contract-compliance analytics.
- **Data:** spend cube, contracts, supplier performance, commodity indices.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - source-to-pay suites;
  - spend-analytics tools;
  - supplier-risk monitoring;
  - autonomous negotiation for tail spend (Pilot to Proven elsewhere).
- **Planning priors:**
  - addressable spend down 2-5%;
  - targeted categories down 3-8%;
  - sourcing-allocation optimisation cuts landed cost 2-6% on affected flows.

## 8. Anomaly detection, leakage and risk

- **Decides:** which invoices, rebates, claims, transactions or sensor readings are wrong or risky.
- **Uses:**
  - billing errors;
  - unbilled services and rentals;
  - rebate and allowance leakage;
  - fraud;
  - quality escapes;
  - asset loss.
- **Methods:**
  - rules plus machine-learning scoring;
  - isolation forests and autoencoders;
  - graph analytics;
  - statistical process control;
  - generative AI to explain alerts.
- **Data:** invoices, contracts, price files, rental or asset ledgers, credit notes, sensor streams.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - revenue-assurance tools;
  - audit-analytics tools;
  - rebate-management platforms;
  - fraud platforms.
- **Planning priors:**
  - leakage pools are often 1-3% of revenue in complex billing;
  - recovery is 25-50% of the identified pool;
  - credit notes and disputes down 20-40%.

## 9. Credit and collections

- **Decides:**
  - credit limits and payment terms;
  - collection priority and channel;
  - dispute routing.
- **Methods:**
  - payment-behaviour and default models;
  - collections prioritisation;
  - cash-application matching;
  - generative-AI dunning and dispute assistants.
- **Data:** receivables ledger, payment history, disputes, external credit data.
- **Readiness:** Proven at scale.
- **Market solutions:**
  - receivables-automation and collections platforms;
  - credit-risk services.
- **Planning priors:**
  - DSO down 3-10 days;
  - bad debt down 10-30%;
  - collector productivity up 20-40%.

## 10. Generative AI and agents for work

- **Decides / does:**
  - drafts quotes, proposals and responses;
  - answers customers and staff;
  - summarises accounts;
  - prepares financial close packs;
  - executes routine multi-step tasks under rules.
- **Uses:**
  - sales copilots (account briefs, next steps);
  - quoting agents;
  - customer-service assistants;
  - order entry from emails and documents;
  - finance close and reconciliation;
  - knowledge search for technicians.
- **Methods:**
  - large language models with retrieval over company knowledge;
  - tool-using agents with guardrails;
  - evaluation harnesses;
  - human-in-the-loop approval.
- **Data:** knowledge bases, CRM, ERP, ticket history, contracts, product data.
- **Readiness:**
  - assistants: Proven at scale;
  - autonomous agents: Pilot to Proven elsewhere.
- **Market solutions:**
  - enterprise copilots;
  - contact-centre AI;
  - sales-engagement AI;
  - agent platforms;
  - document AI.
- **Planning priors:**
  - service handling time down 20-40%;
  - contact deflection 10-30%;
  - selling time up 5-15%;
  - finance process effort down 20-40%.
- **Realisation factor:** only 50-70% of time saved turns into cost removed or absorbed growth.

## 11. Document and contract intelligence

- **Decides / does:**
  - extracts terms, prices, obligations and renewal dates;
  - checks invoices against contracts;
  - reads orders and certificates.
- **Methods:** document AI (layout-aware extraction), clause classification, generative-AI summarisation, matching against master data.
- **Readiness:** Proven at scale.
- **Market solutions:** contract-lifecycle management with AI, intelligent document processing.
- **Planning priors:**
  - 50-80% of documents processed without a human touch;
  - contract-compliance gains feed the leakage and pricing levers.

## 12. Computer vision

- **Decides / does:**
  - inspects quality;
  - counts and identifies items;
  - checks loading, safety and compliance;
  - reads labels and gauges.
- **Uses:** warehouse and yard, production quality, proof of delivery, safety monitoring.
- **Methods:** detection and segmentation models, optical character recognition, edge inference.
- **Readiness:** Proven at scale for inspection and counting.
- **Market solutions:** vision inspection systems, yard and dock vision, mobile capture applications.
- **Planning priors:**
  - defect escapes down 20-50%;
  - manual counting effort down 30-60%.

## 13. Connected assets: telemetry, automatic identification, geofencing

- **Decides / does:**
  - knows where each asset is, who holds it, its fill or condition, and when it moved;
  - enables contactless custody (check-in and check-out without scanning);
  - triggers replenishment;
  - bills rentals accurately.
- **Uses:**
  - returnable containers and cylinders;
  - rental fleets;
  - customer-site tanks and equipment;
  - pallets and tools;
  - vehicles.
- **Methods / technology:**
  - cellular and low-power wide-area sensors;
  - Bluetooth low-energy and RFID tags;
  - GPS;
  - geofences around customer sites, depots and vehicles;
  - smart valves and meters;
  - edge analytics;
  - device management.
- **Data:** asset registry, customer sites, rental contracts, telemetry streams.
- **Readiness:**
  - tank and meter telemetry: Proven at scale;
  - item-level connected small assets: Proven elsewhere to Pilot, depending on cost per tag and connectivity.
- **Market solutions:**
  - IoT platforms;
  - asset-tracking services;
  - smart-container and smart-valve devices;
  - remote-monitoring services.
- **Planning priors:**
  - asset losses down 20-50%;
  - asset fleet needed down 5-15% (capex avoided);
  - rental billing leakage down 20-40%;
  - fewer emergency deliveries.
- **Caution:** state device cost and power or connectivity constraints, and check customer consent for location data.

## 14. Predictive maintenance and asset performance

- **Decides:** when to inspect, repair or replace; which asset to swap before it fails.
- **Methods:**
  - condition monitoring;
  - remaining-useful-life models;
  - anomaly detection on vibration, temperature, pressure and current;
  - reliability-centred maintenance planning.
- **Data:** sensor history, maintenance logs, failure records, operating context.
- **Readiness:** Proven at scale for rotating equipment and fleets.
- **Market solutions:**
  - asset-performance-management suites;
  - enterprise asset-management and maintenance-management systems with AI;
  - monitoring services.
- **Planning priors:**
  - maintenance cost down 10-30%;
  - unplanned downtime down 20-50%;
  - asset life up 10-20%.

## 15. Digital twins and simulation

- **Decides:** how a change will behave before it is made physically (process settings, layout, capacity, network, customer-site integration).
- **Methods:**
  - physics-informed machine learning;
  - process simulation;
  - discrete-event simulation of plants, warehouses and networks;
  - scenario and stress testing;
  - surrogate models for fast optimisation.
- **Readiness:**
  - process and network twins: Proven elsewhere;
  - physics-informed twins at customer sites: Pilot.
- **Market solutions:** digital-twin platforms, process-simulation software, industrial-AI platforms.
- **Planning priors:**
  - throughput or energy efficiency up 3-10%;
  - fewer failed changes;
  - capex deferral through better use of existing capacity.

## 16. Robotics, drones and autonomous inspection

- **Does:**
  - inspects pipelines, tanks, stations and yards;
  - detects leaks, corrosion and structural issues;
  - counts inventory;
  - moves goods.
- **Methods / technology:**
  - aerial drones and ground robots (wheeled or legged) carrying optical, thermal, gas, acoustic and laser sensors;
  - autonomous mobile robots in warehouses;
  - underwater vehicles for subsea assets;
  - AI analysis of the captured data.
- **Readiness:**
  - warehouse mobile robots and drone inspection: Proven elsewhere;
  - autonomous patrols across many sites: Pilot.
- **Market solutions:** robot and drone hardware with analytics services, robotics-as-a-service.
- **Planning priors:**
  - inspection cost down 20-50%;
  - earlier detection reduces incident cost (size as risk reduction);
  - warehouse labour productivity up 10-30%.
- **Sizing:** treat as frontier; size in the appendix with its own capex line.

## 17. Market monitor: macro, demographic, commodity and competitor intelligence

- **Decides:**
  - pricing corridors;
  - capacity and inventory build or cut;
  - what to offer and build, and where;
  - when to buy inputs or capacity;
  - early warning of downturns.
- **Methods:**
  - nowcasting from leading indicators;
  - scenario planning;
  - regional demographic and income models;
  - commodity and energy price forecasting;
  - competitor price and offer tracking;
  - natural-language processing on news and filings.
- **Data:**
  - statistics-agency series (employment, income, population, construction, industrial production, interest rates);
  - commodity and energy indices;
  - competitor web data;
  - news.
- **Readiness:** Proven at scale as analytics. Value depends on the decisions it is wired into.
- **Placement:** use it in both ways described in `07-platform-design.md`: as input features to models, and as a visible monitor for leaders.
- **Planning priors:** size through the decisions it changes, not on its own.

## 18. Experimentation and causal measurement

- **Decides:** whether an initiative really created value, and how much.
- **Methods:**
  - randomised tests and holdouts;
  - geography or branch-level tests;
  - difference-in-differences;
  - synthetic control;
  - uplift measurement.
- **Readiness:** Proven at scale.
- **Market solutions:** experimentation platforms, in-house measurement on the data platform.
- **Value:** no direct value. It is what lets evidence move from hypothesis to partial to priced.

## 19. Process mining and workflow automation

- **Decides / does:**
  - finds where order-to-cash, procure-to-pay and service processes break;
  - automates routine steps.
- **Methods:** event-log process mining, conformance checking, robotic process automation combined with generative AI.
- **Readiness:** Proven at scale.
- **Market solutions:** process-mining tools, automation platforms.
- **Planning priors:**
  - process cost down 10-30%;
  - cycle time down 20-50% in targeted processes.

## 20. Data and platform foundation

- **Provides:**
  - governed data products (customer, product, price and transaction, cost to serve, asset and telemetry, supplier, market);
  - a feature store;
  - model operations (deployment, monitoring, retraining);
  - access control and lineage;
  - integration into the systems where decisions happen.
- **Readiness:** Proven at scale.
- **Market solutions:** cloud data platforms, lakehouse, machine-learning operations platforms, data catalogues and governance tools.
- **Sizing:** cost item and enabler. It carries the Foundation row's one-time and run cost; its value is realised through the engines.

---

## Family-to-lever quick map

| Lever row | Primary families | Supporting families |
|---|---|---|
| Foundation: profit visibility | 4, 20 | 17, 18, 19 |
| Price and customer value | 2, 3 | 1, 8, 10, 11, 17 |
| Cost to serve | 5, 6 | 4, 10, 12, 13, 19 |
| Product cost and sourcing | 7 | 1, 11, 14, 15, 17 |
| Cash and capital | 6, 9, 13 | 1, 14, 15, 17 |
| New revenue models | 3, 13 | 2, 6, 15 |

## Solution-category glossary

| Category | What it covers |
|---|---|
| Price optimisation and management | Price setting, elasticity, guardrails, price waterfall, deal guidance |
| Configure-price-quote | Quote building with rules, approvals and AI deal guidance |
| Revenue management | Capacity- and time-based pricing |
| Demand planning and integrated business planning | Forecasting, consensus, supply-demand balancing |
| Inventory optimisation | Multi-echelon stock targets, replenishment |
| Transportation management and route optimisation | Planning, dispatch, freight |
| Warehouse management and labour management | Slotting, picking, labour plans |
| Source-to-pay and spend analytics | Sourcing, contracts, spend visibility, supplier risk |
| Receivables automation | Credit, collections, cash application, disputes |
| Financial planning and analysis | Driver-based planning, close, profitability |
| CRM and customer data platform | Accounts, interactions, segments, next best action |
| Contact-centre AI | Assistants, routing, summarisation, deflection |
| Asset-performance management and maintenance management | Condition monitoring, work orders, reliability |
| IoT and asset tracking | Devices, connectivity, location, telemetry platforms |
| Digital twin and simulation | Process, plant and network models |
| Robotics and drones | Hardware, autonomy software, inspection analytics |
| Generative-AI and agent platforms | Copilots, agents, retrieval, evaluation |
| Data and machine-learning platforms | Lakehouse, feature store, model operations, governance |
