export type AlertItem = {
  alert_id: string;
  alert_type: string;
  contract_address: string;
  wallet_address: string;
  risk_score: number;
  severity: string;
  timestamp: string;
  description: string;
};

export type Metrics = {
  total_alerts: number;
  high_risk_contracts: number;
  suspicious_wallets: number;
  mev_attacks: number;
  predicted_attacks: number;
};
