import { Helmet } from 'react-helmet-async'
import { 
  MessageCircle, 
  MapPin, 
  Calendar, 
  Plane, 
  Hotel, 
  Car,
  TrendingUp,
  Users,
  Star
} from 'lucide-react'

const HomePage = () => {
  const stats = [
    { name: 'Active Plans', value: '12', icon: MapPin, change: '+2', changeType: 'positive' },
    { name: 'Upcoming Trips', value: '4', icon: Calendar, change: '+1', changeType: 'positive' },
    { name: 'Total Bookings', value: '28', icon: Plane, change: '+5', changeType: 'positive' },
    { name: 'Saved Amount', value: '$2,400', icon: TrendingUp, change: '+12%', changeType: 'positive' },
  ]

  const quickActions = [
    {
      title: 'Start Planning',
      description: 'Create a new travel plan with AI assistance',
      icon: MapPin,
      href: '/travel-plans',
      color: 'bg-blue-500'
    },
    {
      title: 'Chat with AI',
      description: 'Get instant travel advice and recommendations',
      icon: MessageCircle,
      href: '/chat',
      color: 'bg-green-500'
    },
    {
      title: 'Book Flight',
      description: 'Find and book the best flight deals',
      icon: Plane,
      href: '/bookings',
      color: 'bg-purple-500'
    },
    {
      title: 'Reserve Hotel',
      description: 'Book accommodations for your trip',
      icon: Hotel,
      href: '/bookings',
      color: 'bg-orange-500'
    },
  ]

  const recentActivity = [
    {
      id: 1,
      type: 'booking',
      title: 'Flight to Paris booked',
      description: 'Round trip for 2 passengers',
      time: '2 hours ago',
      icon: Plane
    },
    {
      id: 2,
      type: 'plan',
      title: 'Europe trip plan created',
      description: '3 cities, 10 days itinerary',
      time: '1 day ago',
      icon: MapPin
    },
    {
      id: 3,
      type: 'chat',
      title: 'AI chat session',
      description: 'Asked about best time to visit Japan',
      time: '2 days ago',
      icon: MessageCircle
    },
  ]

  return (
    <>
      <Helmet>
        <title>Dashboard - Travel Agent</title>
      </Helmet>

      <div className="space-y-6">
        {/* 欢迎区域 */}
        <div className="bg-gradient-to-r from-primary-600 to-primary-700 rounded-lg p-6 text-white">
          <h1 className="text-2xl font-bold">Welcome back, Tom!</h1>
          <p className="mt-2 text-primary-100">
            Ready to plan your next adventure? Let's make it amazing together.
          </p>
        </div>

        {/* 统计卡片 */}
        <div className="grid grid-cols-1 gap-5 sm:grid-cols-2 lg:grid-cols-4">
          {stats.map((stat) => (
            <div key={stat.name} className="card">
              <div className="card-content">
                <div className="flex items-center">
                  <div className="flex-shrink-0">
                    <stat.icon className="h-8 w-8 text-primary-600" />
                  </div>
                  <div className="ml-5 w-0 flex-1">
                    <dl>
                      <dt className="text-sm font-medium text-gray-500 truncate">
                        {stat.name}
                      </dt>
                      <dd className="flex items-baseline">
                        <div className="text-2xl font-semibold text-gray-900">
                          {stat.value}
                        </div>
                        <div className={`ml-2 flex items-baseline text-sm font-semibold ${
                          stat.changeType === 'positive' ? 'text-green-600' : 'text-red-600'
                        }`}>
                          {stat.change}
                        </div>
                      </dd>
                    </dl>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
          {/* 快速操作 */}
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Quick Actions</h3>
              <p className="card-description">
                Get started with these common tasks
              </p>
            </div>
            <div className="card-content">
              <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
                {quickActions.map((action) => (
                  <a
                    key={action.title}
                    href={action.href}
                    className="relative rounded-lg border border-gray-300 bg-white px-6 py-5 shadow-sm flex items-center space-x-3 hover:border-gray-400 focus-within:ring-2 focus-within:ring-primary-500 focus-within:ring-offset-2"
                  >
                    <div className={`flex-shrink-0 rounded-md p-2 ${action.color}`}>
                      <action.icon className="h-6 w-6 text-white" />
                    </div>
                    <div className="flex-1 min-w-0">
                      <span className="absolute inset-0" aria-hidden="true" />
                      <p className="text-sm font-medium text-gray-900">
                        {action.title}
                      </p>
                      <p className="text-sm text-gray-500">
                        {action.description}
                      </p>
                    </div>
                  </a>
                ))}
              </div>
            </div>
          </div>

          {/* 最近活动 */}
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Recent Activity</h3>
              <p className="card-description">
                Your latest travel activities
              </p>
            </div>
            <div className="card-content">
              <div className="flow-root">
                <ul className="-mb-8">
                  {recentActivity.map((activity, activityIdx) => (
                    <li key={activity.id}>
                      <div className="relative pb-8">
                        {activityIdx !== recentActivity.length - 1 ? (
                          <span
                            className="absolute top-4 left-4 -ml-px h-full w-0.5 bg-gray-200"
                            aria-hidden="true"
                          />
                        ) : null}
                        <div className="relative flex space-x-3">
                          <div>
                            <span className="h-8 w-8 rounded-full bg-primary-100 flex items-center justify-center ring-8 ring-white">
                              <activity.icon className="h-5 w-5 text-primary-600" />
                            </span>
                          </div>
                          <div className="min-w-0 flex-1 pt-1.5 flex justify-between space-x-4">
                            <div>
                              <p className="text-sm text-gray-900">
                                {activity.title}
                              </p>
                              <p className="text-sm text-gray-500">
                                {activity.description}
                              </p>
                            </div>
                            <div className="text-right text-sm whitespace-nowrap text-gray-500">
                              {activity.time}
                            </div>
                          </div>
                        </div>
                      </div>
                    </li>
                  ))}
                </ul>
              </div>
            </div>
          </div>
        </div>

        {/* 推荐内容 */}
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Recommended for You</h3>
            <p className="card-description">
              Based on your travel preferences and history
            </p>
          </div>
          <div className="card-content">
            <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
              <div className="group relative">
                <div className="aspect-w-16 aspect-h-9 w-full overflow-hidden rounded-lg bg-gray-200">
                  <img
                    src="https://images.unsplash.com/photo-1502602898536-47ad22581b52?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1000&q=80"
                    alt="Paris"
                    className="h-full w-full object-cover object-center group-hover:opacity-75"
                  />
                </div>
                <div className="mt-4 flex items-center justify-between">
                  <div>
                    <h4 className="text-sm font-medium text-gray-900">Paris, France</h4>
                    <p className="text-sm text-gray-500">Perfect for romantic getaways</p>
                  </div>
                  <div className="flex items-center">
                    <Star className="h-4 w-4 text-yellow-400 fill-current" />
                    <span className="ml-1 text-sm text-gray-500">4.8</span>
                  </div>
                </div>
              </div>

              <div className="group relative">
                <div className="aspect-w-16 aspect-h-9 w-full overflow-hidden rounded-lg bg-gray-200">
                  <img
                    src="https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1000&q=80"
                    alt="Tokyo"
                    className="h-full w-full object-cover object-center group-hover:opacity-75"
                  />
                </div>
                <div className="mt-4 flex items-center justify-between">
                  <div>
                    <h4 className="text-sm font-medium text-gray-900">Tokyo, Japan</h4>
                    <p className="text-sm text-gray-500">Great for culture and cuisine</p>
                  </div>
                  <div className="flex items-center">
                    <Star className="h-4 w-4 text-yellow-400 fill-current" />
                    <span className="ml-1 text-sm text-gray-500">4.9</span>
                  </div>
                </div>
              </div>

              <div className="group relative">
                <div className="aspect-w-16 aspect-h-9 w-full overflow-hidden rounded-lg bg-gray-200">
                  <img
                    src="https://images.unsplash.com/photo-1512453979798-5ea266f8880c?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1000&q=80"
                    alt="New York"
                    className="h-full w-full object-cover object-center group-hover:opacity-75"
                  />
                </div>
                <div className="mt-4 flex items-center justify-between">
                  <div>
                    <h4 className="text-sm font-medium text-gray-900">New York, USA</h4>
                    <p className="text-sm text-gray-500">Urban adventure awaits</p>
                  </div>
                  <div className="flex items-center">
                    <Star className="h-4 w-4 text-yellow-400 fill-current" />
                    <span className="ml-1 text-sm text-gray-500">4.7</span>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </>
  )
}

export default HomePage
