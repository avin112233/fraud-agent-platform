class GraphAgent:

    def analyze(self, txn):

        risk_score = 0
        reasons = []
        evidence = {}

        device_id = txn["device_id"]
        customer_id = txn["customer_id"]
        merchant = txn["merchant"]
        ip_country = txn["ip_country"]

        # Simulated fraud graph knowledge base
        suspicious_devices = {
            "DVC999": ["CUST003", "CUST011", "CUST021"],
            "DVC888": ["CUST005", "CUST017"]
        }

        risky_merchants = {
            "Crypto Exchange": "High chargeback merchant cluster",
            "Fuel Station": "Known high-velocity merchant category",
            "Electronics Store": "Common resale-fraud merchant category"
        }

        risky_ip_countries = {
            "Nigeria": "Linked to multiple previous suspicious login clusters",
            "Russia": "High-risk geo cluster",
            "China": "Velocity anomaly region"
        }

        # Check shared device graph
        if device_id in suspicious_devices:

            linked_customers = suspicious_devices[device_id]

            evidence["linked_customers"] = linked_customers

            if customer_id in linked_customers:
                risk_score += 0.35
                reasons.append(
                    "Device is part of a suspicious customer-device graph cluster"
                )

            if len(linked_customers) > 2:
                risk_score += 0.25
                reasons.append(
                    "Same device is linked to multiple customer accounts"
                )

        # Check merchant graph
        if merchant in risky_merchants:

            evidence["merchant_cluster"] = risky_merchants[merchant]

            risk_score += 0.20
            reasons.append(
                "Merchant belongs to a high-risk transaction graph cluster"
            )

        # Check geo graph
        if ip_country in risky_ip_countries:

            evidence["ip_country_cluster"] = risky_ip_countries[ip_country]

            risk_score += 0.20
            reasons.append(
                "IP country is linked to historical fraud graph patterns"
            )

        return {
            "agent": "GraphAgent",
            "risk_score": min(risk_score, 1.0),
            "reasons": reasons,
            "evidence": evidence
        }