import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';
import axios from 'axios';
import ThemeToggle from '../components/ThemeToggle';
import './NewArrivalsAnalytics.css';

const NewArrivalsAnalytics: React.FC = () => {
  const navigate = useNavigate();
  const [products, setProducts] = useState<any[]>([]);

  useEffect(() => {
    fetchProducts();
  }, []);

  const fetchProducts = async () => {
    try {
      const response = await axios.get('http://localhost:5000/api/stock');
      const newArrivals = response.data.products.filter((p: any) => p.is_new);
      setProducts(newArrivals);
    } catch (error) {
      console.error('Error:', error);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('currentUser');
    navigate('/');
  };

  const chartData = products.map(p => ({
    name: p.name,
    stock: p.stock,
    target: 100
  }));

  return (
    <div className="new-arrivals-analytics">
      <ThemeToggle />
      
      <header className="analytics-header">
        <div>
          <h1>New Arrivals Analytics</h1>
          <p className="header-subtitle">Winter Collection - Stock & Targets</p>
        </div>
        <button className="btn btn-danger" onClick={handleLogout}>Logout</button>
      </header>

      <div className="management-notes">
        <h2>Management Notes</h2>
        <div className="note-card">
          <p><strong>Priority:</strong> Focus on promoting new shoe line - projected 40% margin increase</p>
          <p><strong>Target:</strong> Sell through 70% of new arrivals stock within 4 weeks</p>
          <p><strong>Display Strategy:</strong> Feature new items at store entrance and checkout areas</p>
        </div>
      </div>

      <div className="stock-section">
        <h2>Stock Levels vs Targets</h2>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={chartData}>
            <CartesianGrid strokeDasharray="3 3" stroke="hsl(var(--border))" />
            <XAxis dataKey="name" stroke="hsl(var(--foreground))" />
            <YAxis stroke="hsl(var(--foreground))" />
            <Tooltip contentStyle={{ background: 'hsl(var(--card))', border: '1px solid hsl(var(--border))' }} />
            <Legend />
            <Bar dataKey="stock" fill="#0070C0" name="Current Stock" />
            <Bar dataKey="target" fill="#95E1D3" name="Sales Target" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      <div className="products-table">
        <h2>New Arrivals Inventory</h2>
        <table>
          <thead>
            <tr>
              <th>Product</th>
              <th>Category</th>
              <th>Current Stock</th>
              <th>Sales Target</th>
              <th>Status</th>
            </tr>
          </thead>
          <tbody>
            {products.map(p => (
              <tr key={p.product_code}>
                <td>{p.name}</td>
                <td>{p.category}</td>
                <td>{p.stock}</td>
                <td>100 units</td>
                <td className="status-new">New Arrival</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="action-buttons">
        <button className="btn btn-primary" onClick={() => navigate('/merchandiser/scene-builder')}>
          Go to Store Layout Builder
        </button>
        <button className="btn btn-secondary" onClick={() => navigate('/merchandiser/new-arrivals')}>
          Back to New Arrivals
        </button>
      </div>
    </div>
  );
};

export default NewArrivalsAnalytics;
