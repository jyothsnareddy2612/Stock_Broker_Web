import { gql } from "@apollo/client";
import { useEffect, useState } from "react";

import { apolloClient } from "../client/apollo";

const DASHBOARD_QUERY = gql`
  query DashboardQuery {
    stockPrice(symbol: "AAPL") {
      symbol
      price
      timestamp
    }
    historicalData(symbol: "TCS", startDate: "2022-01-01", endDate: "2022-01-02") {
      date
      open
      high
      low
      close
      volume
    }
    companyInfo(symbol: "INFY") {
      name
      sector
      ceo
      headquarters
      description
    }
    userPortfolio(userId: "123") {
      cashBalance
      totalValue
      holdings {
        symbol
        quantity
        averagePrice
      }
    }
  }
`;

export function useGraphqlDashboard() {
  const [data, setData] = useState<string>("");

  useEffect(() => {
    apolloClient.query({ query: DASHBOARD_QUERY }).then((result) => {
      setData(JSON.stringify(result.data, null, 2));
    });
  }, []);

  return data;
}
