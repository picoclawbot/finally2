import { useState, useEffect } from 'react';

const MarketData = () => {
  const [marketData, setMarketData] = useState({});
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [selectedTicker, setSelectedTicker] = useState('AAPL');

  useEffect(() => {
    // Fetch initial market data for selected ticker
    const fetchMarketData = async () => {
      try {
        setLoading(true);
        const response = await fetch(`/api/market-data/${selectedTicker}`, {
          headers: {
            'Authorization': `Bearer demo-token` // Mock token
          }
        });
        
        if (!response.ok) {
          throw new Error('Failed to fetch market data');
        }
        
        const data = await response.json();
        setMarketData(data);
        setError(null);
      } catch (err) {
        setError(err.message);
        setMarketData(null);
      } finally {
        setLoading(false);
      }
    };

    fetchMarketData();
  }, [selectedTicker]);

  // Simulate real-time updates (in a real app, this would use SSE/WebSocket)
  useEffect(() => {
    const interval = setInterval(() => {
      // In a real implementation, we'd get updates from SSE
      // For demo, we'll just refetch periodically
      fetchMarketData();
    }, 5000); // Update every 5 seconds

    return () => clearInterval(interval);
  }, [selectedTicker]);

  const handleTickerChange = (e) => {
    setSelectedTicker(e.target.value.toUpperCase());
  };

  if (loading) return <div className="text-center py-8">Loading market data...</div>;
  if (error) return <div className="text-center text-red-500 py-8">Error: {error}</div>;
  if (!marketData) return <div className="text-center py-8">No market data available</div>;

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center mb-4">
        <h3 className="text-lg font-medium">Market Data</h3>
        <select
          value={selectedTicker}
          onChange={handleTickerChange}
          className="px-3 py-2 border rounded"
        >
          <option value="AAPL">AAPL</option>
          <option value="GOOGL">GOOGL</option>
          <option value="MSFT">MSFT</option>
          <option value="TSLA">TSLA</option>
          <option value="AMZN">AMZN</option>
          <option value="META">META</option>
          <option value="NVDA">NVDA</option>
          <option value="NFLX">NFLX</option>
          <option value="AMD">AMD</option>
          <option value="INTC">INTC</option>
        </select>
      </div>
      
      <div className="bg-gray-50 p-6 rounded">
        <div className="text-2xl font-bold text-center mb-4">
          {marketData.ticker}
        </div>
        
        <div className="text-4xl font-bold text-center mb-2">
          ${marketData.price.toFixed(2)}
        </div>
        
        <div className="text-center mb-4">
          <span className={marketData.change >= 0 ? 'text-green-600' : 'text-red-600'}>
            {marketData.change >= 0 ? '+' : ''}${marketData.change.toFixed(2)} 
            ({marketData.change_percent >= 0 ? '+' : ''}${marketData.change_percent.toFixed(2)}%)
          </span>
        </div>
        
        <div className="grid grid-cols-2 gap-4 text-sm text-gray-600">
          <div>Volume:</div>
          <div className="text-right">{marketData.volume.toLocaleString()}</div>
          
          <div>Last Updated:</div>
          <div className="text-right">
            {new Date(marketData.timestamp).toLocaleTimeString()}
          </div>
        </div>
      </div>
    </div>
  );
};

export default MarketData;