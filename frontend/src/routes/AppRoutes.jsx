import React from 'react';
import { Navigate, Route, Routes } from 'react-router-dom';
import LoginPage from '../pages/LoginPage';
import RegisterPage from '../pages/RegisterPage';
import DashboardPage from '../pages/DashboardPage';
import QueryWorkspacePage from '../pages/QueryWorkspacePage';
import { useAuth } from '../context/AuthContext';

const Protected = ({ children }) => {
  const { token } = useAuth();
  return token ? children : <Navigate to="/login" replace />;
};

export default function AppRoutes() {
  return <Routes>
    <Route path='/login' element={<LoginPage />} />
    <Route path='/register' element={<RegisterPage />} />
    <Route path='/' element={<Protected><DashboardPage /></Protected>} />
    <Route path='/query' element={<Protected><QueryWorkspacePage /></Protected>} />
  </Routes>;
}