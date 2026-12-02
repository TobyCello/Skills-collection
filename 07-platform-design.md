# Step 7: One decision platform

## 7.1 Why one platform

- **Shared data, engines and users.** Many initiatives draw on the same data, the same engines and the same users.
- **What one platform achieves:**
  - It lowers cost.
  - It avoids thirty disconnected pilots.
  - It gives the story one memorable object.
- **Integrate, don't append.** Fold similar ideas into the same engine rather than adding sub-bullets.

## 7.2 Platform canvas (fill every field)

| Field | Content |
|---|---|
| Name and purpose | Brand name. One sentence on which decisions it improves, and for whom. |
| Objective metrics | Weighted EBITDA, cash and capex, each separate. Customer KPIs: service level, on-time-in-full, churn, satisfaction. |
| Serving functions | Sales, pricing, supply and sourcing, operations and logistics, service, finance, leadership |
| Engines | The shared model services (7.3), each listing the initiatives it powers |
| Techniques | Forecasting, elasticity, optimisation, anomaly detection, recommendation, generative AI, simulation, computer vision, physical sensing |
| Data foundation | Data products: customer, product, price and transaction, cost to serve, asset and telemetry, supplier, market |
| Decision rights | Automated, recommended with approval, or informational. Who approves. Guardrails. |
| Delivery surfaces | Where decisions appear: CRM, quoting, ERP, dispatch, customer portal, mobile, leadership dashboard |
| Measurement | Experimentation and value-tracking layer |

**Summary table** (values tie to the register):

| Engine | Objective | Serving functions | Techniques | Key data | Initiatives | EBITDA | Cash | Capex |
|---|---|---|---|---|---|---|---|---|

## 7.3 Standard engines (rename to fit the company)

1. **Profit visibility (foundation):**
   - a granular P&L by customer, product, route and site;
   - a cost-to-serve model;
   - shared data products.
2. **Demand and price engine:**
   - demand forecasting;
   - explicit price elasticity (own-price, cross-price, by segment);
   - willingness to pay;
   - price and deal optimisation.

   Elasticity always sits here, so pricing, promotion, product and capacity decisions share one view of demand.
3. **Customer value engine:**
   - churn;
   - lifetime value;
   - next best action;
   - service tiers;
   - attach services.
4. **Network and cost-to-serve engine:**
   - routing and scheduling;
   - network design;
   - delivery fees and minimum orders.
5. **Supply and inventory engine:**
   - replenishment;
   - multi-echelon stock;
   - sourcing allocation;
   - procurement.
6. **Asset and operations engine:**
   - telemetry and connected assets;
   - predictive maintenance;
   - digital twins;
   - energy.
7. **Risk and anomaly engine:**
   - credit and collections;
   - billing and rebate leakage;
   - fraud;
   - quality.
8. **Market monitor:**
   - macro, demographic, commodity and competitor signals;
   - scenarios;
   - early warnings.
9. **Generative-AI work layer:** copilots and agents for sales, service, quoting, contracts and finance close.

## 7.4 Macro and demographic data: use them both ways

- **As model features,** inside the demand, price, credit and capacity models. Examples:
  - interest rates;
  - employment;
  - income and population by region;
  - construction and industrial-production indices;
  - commodity and energy prices.

  Keep only features that improve out-of-sample accuracy. Most of the measurable value sits here.
- **As a market monitor:** a visible leadership view built around:
  - leading indicators;
  - scenario ranges;
  - early-warning thresholds.

  It feeds planning, pricing corridors, capacity and inventory build, and decisions on what to offer or build, and where. Size it through the decisions it changes. Put the monitor itself in the Foundation row as an enabler.
- **Recommendation: do both.** The monitor is the artefact executives see. The features carry the value.

## 7.5 New business models extend the core business; they do not replace it

| Direction | What it does | Examples | Value logic |
|---|---|---|---|
| Attract | Makes the core offer easier to buy, bringing new customers and volume | Financing, managed inventory, service tiers, digital self-service, bundles | New volume x CM% |
| Retain and deepen | Monetises the relationship with the installed base over its lifetime | Monitoring, maintenance, renewal or refinance, upgrades, cross-sell | Customer base x retention or attach uplift x margin |
| Capital-light recurring | Recurring cash flow with little capital | Subscriptions, data services, software, monitoring fees | Subscribers x price x margin. Show capital needs. |

- **Separate row.** Size new models in the optional "New revenue models" lever row. Evidence is usually hypothesis until a pilot exists.
- **Financial-services attach** (financing, insurance, leasing):
  - Analyse it separately, because its balance sheet and regulatory profile differ.
  - AI improves pricing, approval speed, capture rate and risk.
  - Macro and market signals help time offers, for example refinancing when rates fall.

## 7.6 Outputs

1. A platform canvas and engine table whose values tie to the register.
2. An architecture sketch in words (data products → engines → delivery surfaces → measurement). Draw it only when the user asks.
3. The placement of macro and demographic data, and of new business models.
