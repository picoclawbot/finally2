import { useState, useEffect } from 'react';

const Portfolio = () => {
  const [portfolio, setPortfolio] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchPortfolio = async () => {
      try {
        setLoading(true);
        const response = await fetch('/api/portfolio', {
          headers: {
            'Authorization': `Bearer demo-token` // Mock token
          }
        });
        
        if (!response.ok) {
          throw new Error('Failed to fetch portfolio');
        }
        
        const data = await response.json();
        setPortfolio(data);
        setError(null);
      } catch (err) {
        setError(err.message);
        setPortfolio(null);
      } finally {
        setLoading(false);
      }
    };

    fetchPortfolio();
  }, []);

  if (loading) return <div className="text-center py-8">Loading portfolio...</div>;
  if (error) return <div className="text-center text-red-500 py-8">Error: {error}</div>;
  if (!portfolio) return <div className="text-center py-8">No portfolio data available</div>;

  return (
    <div className="space-y-4">
      <div className="text-lg font-medium">Total Value: ${portfolio.total_value.toFixed(2)}</div>
      <div className="text-lg font-medium">Cash Balance: ${portfolio.cash_balance.toFixed(2)}</div>
      <div className="bg-gray-50 p-4 rounded">
        <h3 className="font-semibold mb-2">Positions</h3>
        {portfolio.positions && portfolio.positions.length > 0 ? (
          <ul className="space-y-2">
            {portfolio.positions.map((pos) => (
              <li key={pos.id} className="flex justify-between text-sm">
                <span>{pos.ticker}</span>
                <span>
                  {pos.quantity} shares @ ${pos.average_cost.toFixed(2)}
                </span>
                <span className={pos.unrealized_pnl >= 0 ? 'text-green-600' : 'text-red-600'}>
                  ${pos.unrealized_pnl.toFixed(2)}
                </span>
              </li>
            ))}
          </ul>
        ) : (
          <p className="text-gray-500 text-center py-2">No positions</p>
        )}
      </div>
    </div>
  );
};

export default Portfolio;