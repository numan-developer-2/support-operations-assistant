# Data Dictionary

## Orders (`data/orders.json`)
Every field in the order record is read-only for the assistant.

| Field | Type | Allowed Values | Example | Privacy Note |
| :--- | :--- | :--- | :--- | :--- |
| `order_id` | String | `ORD-\d{4}` | `ORD-2001` | Public identifier. |
| `customer_ref` | String | `CUST-\d{4}` | `CUST-1001` | Pseudonymous reference. |
| `order_date` | String (ISO) | YYYY-MM-DD | `2026-12-25` | - |
| `status` | String | `processing`, `packed`, `shipped`, `delivered`, `delayed`, `cancelled`, `return_requested` | `shipped` | - |
| `items` | Array | Objects with `product` and `qty` | `[{"product": "X", "qty": 1}]` | - |
| `carrier` | String | `GreenPost`, `ElectriLeaf`, `null` | `GreenPost` | - |
| `tracking_number` | String | - | `GP123456789` | - |
| `estimated_delivery` | String (ISO) | YYYY-MM-DD | `2026-12-30` | - |
| `delivered_date` | String (ISO) | YYYY-MM-DD | `2026-11-28` | - |
| `order_total` | Float | > 0 | `15.50` | - |
| `currency` | String | `GBP` | `GBP` | - |
| `delivery_zone` | String | `Zone 1`, `Zone 2`, `Zone 3` | `Zone 1` | - |

## Tickets (`data/ticket_format.json`)
DRAFT format for support tickets created in Part 2.

| Field | Type | Allowed Values | Example | Privacy Note |
| :--- | :--- | :--- | :--- | :--- |
| `ticket_id` | String | `TKT-\d{5}` | `TKT-00001` | Internal ID. |
| `order_id` | String | `ORD-\d{4}` | `ORD-2001` | Refers to order. |
| `category` | Enum | `delivery`, `returns`, `warranty`, `support`, `other` | `delivery` | - |
| `priority` | Enum | `low`, `medium`, `high`, `urgent` | `medium` | - |
| `summary` | String | - | `Customer hasn't received package.` | - |
| `suggested_policy_refs` | Array | `(DEL\|RET\|WAR\|SUP)-\d{2}` | `["DEL-02"]` | Policy citations. |
| `status` | String | `DRAFT` | `DRAFT` | - |
| `requires_approval` | Boolean | `true` | `true` | Human gate. |
| `created_at` | String (ISO) | date-time | `2026-12-28T10:00:00Z` | - |

## Policy ID Scheme
- **DEL**: Delivery Policy (`data/policies/delivery.md`)
- **RET**: Returns Policy (`data/policies/returns.md`)
- **WAR**: Warranty Policy (`data/policies/warranty.md`)
- **SUP**: Support Policy (`data/policies/support.md`)
- **Regex**: `^(DEL|RET|WAR|SUP)-\d{2}$`
