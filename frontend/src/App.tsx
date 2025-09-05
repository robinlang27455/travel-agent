import { Routes, Route } from 'react-router-dom'
import { Helmet } from 'react-helmet-async'

import Layout from '@/components/Layout'
import HomePage from '@/pages/HomePage'
import ChatPage from '@/pages/ChatPage'
import TravelPlansPage from '@/pages/TravelPlansPage'
import BookingsPage from '@/pages/BookingsPage'
import ProfilePage from '@/pages/ProfilePage'
import LoginPage from '@/pages/LoginPage'
import RegisterPage from '@/pages/RegisterPage'
import NotFoundPage from '@/pages/NotFoundPage'

function App() {
  return (
    <>
      <Helmet>
        <title>Travel Agent - Your AI Travel Assistant</title>
        <meta name="description" content="AI-powered travel planning and booking assistant" />
      </Helmet>
      
      <Routes>
        {/* 公开路由 */}
        <Route path="/login" element={<LoginPage />} />
        <Route path="/register" element={<RegisterPage />} />
        
        {/* 受保护的路由 */}
        <Route path="/" element={<Layout />}>
          <Route index element={<HomePage />} />
          <Route path="chat" element={<ChatPage />} />
          <Route path="travel-plans" element={<TravelPlansPage />} />
          <Route path="bookings" element={<BookingsPage />} />
          <Route path="profile" element={<ProfilePage />} />
        </Route>
        
        {/* 404页面 */}
        <Route path="*" element={<NotFoundPage />} />
      </Routes>
    </>
  )
}

export default App
