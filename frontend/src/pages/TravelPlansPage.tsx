import { Helmet } from 'react-helmet-async'
import { Plus, MapPin, Calendar, DollarSign, MoreVertical } from 'lucide-react'

const TravelPlansPage = () => {
  const travelPlans = [
    {
      id: 1,
      title: 'European Adventure',
      description: 'A 2-week journey through Europe\'s most beautiful cities',
      destinations: ['Paris', 'Rome', 'Barcelona'],
      startDate: '2024-03-15',
      endDate: '2024-03-29',
      budget: 5000,
      status: 'confirmed',
      image: 'https://images.unsplash.com/photo-1502602898536-47ad22581b52?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
    },
    {
      id: 2,
      title: 'Asian Discovery',
      description: 'Exploring the vibrant cultures of Southeast Asia',
      destinations: ['Tokyo', 'Bangkok', 'Singapore'],
      startDate: '2024-06-01',
      endDate: '2024-06-15',
      budget: 3500,
      status: 'planning',
      image: 'https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
    },
    {
      id: 3,
      title: 'American Road Trip',
      description: 'Coast to coast adventure across the United States',
      destinations: ['New York', 'Chicago', 'Los Angeles'],
      startDate: '2024-09-10',
      endDate: '2024-09-25',
      budget: 4000,
      status: 'draft',
      image: 'https://images.unsplash.com/photo-1512453979798-5ea266f8880c?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80'
    }
  ]

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'confirmed':
        return 'bg-green-100 text-green-800'
      case 'planning':
        return 'bg-yellow-100 text-yellow-800'
      case 'draft':
        return 'bg-gray-100 text-gray-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  return (
    <>
      <Helmet>
        <title>Travel Plans - Travel Agent</title>
      </Helmet>

      <div className="space-y-6">
        {/* 页面头部 */}
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-bold text-gray-900">Travel Plans</h1>
            <p className="mt-1 text-sm text-gray-500">
              Manage and organize your travel itineraries
            </p>
          </div>
          <button className="btn-primary btn-md">
            <Plus className="h-4 w-4 mr-2" />
            New Plan
          </button>
        </div>

        {/* 旅行计划网格 */}
        <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {travelPlans.map((plan) => (
            <div key={plan.id} className="card overflow-hidden hover:shadow-lg transition-shadow">
              <div className="aspect-w-16 aspect-h-9">
                <img
                  src={plan.image}
                  alt={plan.title}
                  className="h-48 w-full object-cover"
                />
              </div>
              <div className="card-content">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <h3 className="text-lg font-semibold text-gray-900">
                      {plan.title}
                    </h3>
                    <p className="mt-1 text-sm text-gray-500">
                      {plan.description}
                    </p>
                  </div>
                  <button className="text-gray-400 hover:text-gray-600">
                    <MoreVertical className="h-5 w-5" />
                  </button>
                </div>

                <div className="mt-4 space-y-2">
                  <div className="flex items-center text-sm text-gray-500">
                    <MapPin className="h-4 w-4 mr-2" />
                    <span>{plan.destinations.join(', ')}</span>
                  </div>
                  <div className="flex items-center text-sm text-gray-500">
                    <Calendar className="h-4 w-4 mr-2" />
                    <span>
                      {new Date(plan.startDate).toLocaleDateString()} - {new Date(plan.endDate).toLocaleDateString()}
                    </span>
                  </div>
                  <div className="flex items-center text-sm text-gray-500">
                    <DollarSign className="h-4 w-4 mr-2" />
                    <span>Budget: ${plan.budget.toLocaleString()}</span>
                  </div>
                </div>

                <div className="mt-4 flex items-center justify-between">
                  <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getStatusColor(plan.status)}`}>
                    {plan.status.charAt(0).toUpperCase() + plan.status.slice(1)}
                  </span>
                  <div className="flex space-x-2">
                    <button className="text-sm text-primary-600 hover:text-primary-700">
                      View
                    </button>
                    <button className="text-sm text-gray-600 hover:text-gray-700">
                      Edit
                    </button>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* 空状态 */}
        {travelPlans.length === 0 && (
          <div className="text-center py-12">
            <MapPin className="mx-auto h-12 w-12 text-gray-400" />
            <h3 className="mt-2 text-sm font-medium text-gray-900">No travel plans</h3>
            <p className="mt-1 text-sm text-gray-500">
              Get started by creating a new travel plan.
            </p>
            <div className="mt-6">
              <button className="btn-primary btn-md">
                <Plus className="h-4 w-4 mr-2" />
                New Plan
              </button>
            </div>
          </div>
        )}
      </div>
    </>
  )
}

export default TravelPlansPage
