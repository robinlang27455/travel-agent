import { Helmet } from 'react-helmet-async'
import { Plane, Hotel, Car, Calendar, MapPin } from 'lucide-react'

const BookingsPage = () => {
  const bookings = [
    {
      id: 1,
      type: 'flight',
      title: 'Flight to Paris',
      description: 'Round trip for 2 passengers',
      date: '2024-03-15',
      amount: 1200,
      status: 'confirmed',
      confirmationNumber: 'ABC123',
      icon: Plane
    },
    {
      id: 2,
      type: 'hotel',
      title: 'Hotel in Rome',
      description: '3 nights at Grand Hotel',
      date: '2024-03-18',
      amount: 450,
      status: 'confirmed',
      confirmationNumber: 'DEF456',
      icon: Hotel
    },
    {
      id: 3,
      type: 'car',
      title: 'Car Rental',
      description: '7 days in Barcelona',
      date: '2024-03-20',
      amount: 280,
      status: 'pending',
      confirmationNumber: 'GHI789',
      icon: Car
    }
  ]

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'confirmed':
        return 'bg-green-100 text-green-800'
      case 'pending':
        return 'bg-yellow-100 text-yellow-800'
      case 'cancelled':
        return 'bg-red-100 text-red-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  return (
    <>
      <Helmet>
        <title>Bookings - Travel Agent</title>
      </Helmet>

      <div className="space-y-6">
        {/* 页面头部 */}
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Bookings</h1>
          <p className="mt-1 text-sm text-gray-500">
            Manage your flight, hotel, and car rental bookings
          </p>
        </div>

        {/* 预订列表 */}
        <div className="space-y-4">
          {bookings.map((booking) => (
            <div key={booking.id} className="card">
              <div className="card-content">
                <div className="flex items-start space-x-4">
                  <div className="flex-shrink-0">
                    <div className="h-12 w-12 rounded-lg bg-primary-100 flex items-center justify-center">
                      <booking.icon className="h-6 w-6 text-primary-600" />
                    </div>
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between">
                      <h3 className="text-lg font-semibold text-gray-900">
                        {booking.title}
                      </h3>
                      <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getStatusColor(booking.status)}`}>
                        {booking.status.charAt(0).toUpperCase() + booking.status.slice(1)}
                      </span>
                    </div>
                    <p className="mt-1 text-sm text-gray-500">
                      {booking.description}
                    </p>
                    <div className="mt-2 flex items-center space-x-4 text-sm text-gray-500">
                      <div className="flex items-center">
                        <Calendar className="h-4 w-4 mr-1" />
                        {new Date(booking.date).toLocaleDateString()}
                      </div>
                      <div className="flex items-center">
                        <span className="font-medium text-gray-900">
                          ${booking.amount}
                        </span>
                      </div>
                      <div className="flex items-center">
                        <span className="text-xs">
                          Confirmation: {booking.confirmationNumber}
                        </span>
                      </div>
                    </div>
                  </div>
                  <div className="flex-shrink-0">
                    <div className="flex space-x-2">
                      <button className="text-sm text-primary-600 hover:text-primary-700">
                        View
                      </button>
                      <button className="text-sm text-gray-600 hover:text-gray-700">
                        Modify
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>

        {/* 空状态 */}
        {bookings.length === 0 && (
          <div className="text-center py-12">
            <Calendar className="mx-auto h-12 w-12 text-gray-400" />
            <h3 className="mt-2 text-sm font-medium text-gray-900">No bookings</h3>
            <p className="mt-1 text-sm text-gray-500">
              Your bookings will appear here once you make a reservation.
            </p>
          </div>
        )}
      </div>
    </>
  )
}

export default BookingsPage
