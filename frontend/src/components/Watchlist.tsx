import { useState, useEffect } from 'react';

const Watchlist = () => {
  const [watchlist, setWatchlist] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [newTicker, setNewTicker] = useState('');

  useEffect(() => {
    const fetchWatchlist = async () => {
      try {
        setLoading(true);
        const response = await fetch('/api/watchlist', {
          headers: {
            'Authorization': `Bearer demo-token` // Mock token
          }
        });
        
        if (!response.ok) {
          throw new Error('Failed to fetch watchlist');
        }
        
        const data = await response.json();
        setWatchlist(data);
        setError(null);
      } catch (err) {
        setError(err.message);
        setWatchlist([]);
      } finally {
        setLoading(false);
      }
    };

    fetchWatchlist();
  }, []);

  const addToWatchlist = async (e) => {
    e.preventDefault();
    if (!newTicker.trim()) return;

    try {
      const response = await fetch('/api/watchlist', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer demo-token`
        },
        body: JSON.stringify({ ticker: newTicker.toUpperCase() })
      });
      
      if (!response.ok) {
        throw new Error('Failed to add to watchlist');
      }
      
      const data = await response.json();
      setWatchlist([...watchlist, data]);
      setNewTicker('');
    } catch (err) {
      setError(err.message);
    }
  };

  const removeFromWatchlist = async (id) => {
    try {
      const response = await fetch(`/api/watchlist/${id}`, {
        method: 'DELETE',
        headers: {
          'Authorization': `Bearer demo-token`
        }
      });
      
      if (!response.ok) {
        throw new Error('Failed to remove from watchlist');
      }
      
      setWatchlist(watchlist.filter(item => item.id !== id));
    } catch (err) {
      setError(err.message);
    }
  };

  if (loading) return <div className="text-center py-8">Loading watchlist...</div>;
  if (error) return <div className="text-center text-red-500 py-8">Error: {error}</div>;

  return (
    <div className="space-y-4">
      <form onSubmit={addToWatchlist} className="flex gap-2 mb-4">
        <input
          type="text"
          value={newTicker}
          onChange={(e) => setNewTicker(e.target.value)}
          placeholder="Enter ticker symbol"
          className="flex-1 px-3 py-2 border rounded"
        />
        <button type="submit" className="bg-blue-500 text-white px-4 py-2 rounded hover:bg-blue-600">
          Add
        </button>
      </form>
      
      {watchlist.length > 0 ? (
        <ul className="space-y-2">
          {watchlist.map((item) => (
            <li key={item.id} className="flex justify-between items-center p-2 bg-gray-50 rounded">
              <span className="font-medium">{item.ticker}</span>
              <button
                onClick={() => removeFromWatchlist(item.id)}
                className="text-red-500 hover:text-red-700"
              >
                ×
              </button>
            </li>
          ))}
        </ul>
      ) : (
        <p className="text-gray-500 text-center py-4">Your watchlist is empty. Add some tickers to get started.</p>
      )}
    </div>
  );
};

export default Watchlist;