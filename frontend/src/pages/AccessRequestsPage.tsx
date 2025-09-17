import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card'
import { Button } from '@/components/ui/Button'
import { Badge } from '@/components/ui/Badge'
import { formatDate, getStatusColor } from '@/lib/utils'
import { FileText, Plus, Clock, CheckCircle, XCircle } from 'lucide-react'

export function AccessRequestsPage() {
  // Mock data for demonstration
  const requests = [
    {
      id: 1,
      requester: 'john.doe@company.com',
      resource: 'GCP Production Project',
      role: 'Editor',
      status: 'pending',
      justification: 'Need access to deploy new feature to production',
      requestedAt: '2024-01-15T10:30:00Z',
      priority: 'high',
    },
    {
      id: 2,
      requester: 'jane.smith@company.com',
      resource: 'GitHub Private Repository',
      role: 'Contributor',
      status: 'approved',
      justification: 'Joining the mobile development team',
      requestedAt: '2024-01-14T14:20:00Z',
      approvedAt: '2024-01-15T09:15:00Z',
      approver: 'admin@company.com',
      priority: 'normal',
    },
    {
      id: 3,
      requester: 'bob.wilson@company.com',
      resource: 'Slack Admin Channel',
      role: 'Admin',
      status: 'rejected',
      justification: 'Need admin access to manage team channels',
      requestedAt: '2024-01-13T16:45:00Z',
      reviewedAt: '2024-01-14T11:30:00Z',
      reviewer: 'admin@company.com',
      rejectionReason: 'Insufficient business justification',
      priority: 'low',
    },
  ]

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'pending':
        return <Clock className="h-4 w-4" />
      case 'approved':
        return <CheckCircle className="h-4 w-4" />
      case 'rejected':
        return <XCircle className="h-4 w-4" />
      default:
        return <FileText className="h-4 w-4" />
    }
  }

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case 'high':
        return 'danger'
      case 'normal':
        return 'warning'
      case 'low':
        return 'secondary'
      default:
        return 'outline'
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-gray-900 dark:text-white">
            Access Requests
          </h1>
          <p className="mt-2 text-sm text-gray-600 dark:text-gray-400">
            Review and manage access requests from users
          </p>
        </div>
        <Button>
          <Plus className="h-4 w-4 mr-2" />
          New Request
        </Button>
      </div>

      {/* Stats Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <div className="p-2 bg-yellow-100 dark:bg-yellow-900/20 rounded-lg">
                <Clock className="h-5 w-5 text-yellow-600 dark:text-yellow-400" />
              </div>
              <CardTitle className="text-lg">Pending</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {requests.filter(r => r.status === 'pending').length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              Awaiting review
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <div className="p-2 bg-green-100 dark:bg-green-900/20 rounded-lg">
                <CheckCircle className="h-5 w-5 text-green-600 dark:text-green-400" />
              </div>
              <CardTitle className="text-lg">Approved</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {requests.filter(r => r.status === 'approved').length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              This month
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <div className="p-2 bg-red-100 dark:bg-red-900/20 rounded-lg">
                <XCircle className="h-5 w-5 text-red-600 dark:text-red-400" />
              </div>
              <CardTitle className="text-lg">Rejected</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {requests.filter(r => r.status === 'rejected').length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              This month
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Requests List */}
      <Card>
        <CardHeader>
          <CardTitle>Recent Requests</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {requests.map((request) => (
              <div
                key={request.id}
                className="border rounded-lg p-4 hover:bg-gray-50 dark:hover:bg-gray-800"
              >
                <div className="flex items-start justify-between">
                  <div className="flex items-start space-x-4">
                    <div className="p-2 bg-gray-100 dark:bg-gray-800 rounded-lg">
                      {getStatusIcon(request.status)}
                    </div>
                    <div className="flex-1">
                      <div className="flex items-center space-x-2 mb-1">
                        <h3 className="font-medium text-gray-900 dark:text-white">
                          {request.requester}
                        </h3>
                        <Badge variant={getPriorityColor(request.priority)} className="text-xs">
                          {request.priority}
                        </Badge>
                      </div>
                      <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">
                        Requesting <span className="font-medium">{request.role}</span> access to{' '}
                        <span className="font-medium">{request.resource}</span>
                      </p>
                      <p className="text-sm text-gray-500 dark:text-gray-400 mb-2">
                        "{request.justification}"
                      </p>
                      <div className="flex items-center space-x-4 text-xs text-gray-500 dark:text-gray-400">
                        <span>Requested {formatDate(request.requestedAt)}</span>
                        {request.approvedAt && (
                          <span>Approved {formatDate(request.approvedAt)}</span>
                        )}
                        {request.reviewedAt && (
                          <span>Reviewed {formatDate(request.reviewedAt)}</span>
                        )}
                      </div>
                      {request.rejectionReason && (
                        <p className="text-sm text-red-600 dark:text-red-400 mt-2">
                          Rejection reason: {request.rejectionReason}
                        </p>
                      )}
                    </div>
                  </div>
                  <div className="flex items-center space-x-2">
                    <Badge variant={request.status === 'pending' ? 'warning' : request.status === 'approved' ? 'success' : 'danger'}>
                      {request.status}
                    </Badge>
                    {request.status === 'pending' && (
                      <div className="flex space-x-2">
                        <Button variant="outline" size="sm">
                          Reject
                        </Button>
                        <Button size="sm">
                          Approve
                        </Button>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
