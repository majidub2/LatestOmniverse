import React from 'react';
import { useNavigate } from 'react-router-dom';
import ThemeToggle from '../components/ThemeToggle';
import './NewArrivals.css';

const NewArrivals: React.FC = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem('currentUser');
    navigate('/');
  };

  return (
    <div className="new-arrivals-page">
      <ThemeToggle />
      <header className="page-header">
        <div className="logo-section">
          <span className="logo-badge">INFOSYS</span>
          <span className="logo-text">AI STUDIO</span>
        </div>
        <button className="logout-btn" onClick={handleLogout}>Logout</button>
      </header>

      <div className="new-arrivals-content">
        <h1 className="page-title">New Arrivals - Winter Collection</h1>
        <p className="page-subtitle">Select an option to proceed with merchandising</p>

        <div className="arrivals-grid">
          <div className="arrival-card" onClick={() => navigate('/merchandiser/new-arrivals-analytics')}>
            <h2>Analytics Dashboard</h2>
            <p>View stock levels, target sales, and management notes for new arrivals</p>
          </div>

          <div className="arrival-card" onClick={() => navigate('/merchandiser/scene-builder')}>
            <h2>Store Layout Builder</h2>
            <p>Choose 2D or 3D viewer to arrange new arrivals in store</p>
          </div>
        </div>

        <div className="back-section">
          <button className="btn btn-secondary" onClick={() => navigate('/merchandiser/user-stories')}>
            Back to All Features
          </button>
        </div>
      </div>
    </div>
  );
};

export default NewArrivals;
