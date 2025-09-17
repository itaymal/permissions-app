import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card'
import { Button } from '@/components/ui/Button'
import { Badge } from '@/components/ui/Badge'
import { Key, Plus, Cloud, Github, MessageSquare } from 'lucide-react'

export function PermissionsPage() {
  // Mock data for demonstration
  const permissions = [
    {
      id: 1,
      name: 'GCP Project Viewer',
      description: 'View GCP project resources',
      resourceType: 'gcp',
      action: 'read',
      riskLevel: 'low',
      usedBy: 45,
    },
    {
      id: 2,
      name: 'GCP Project Editor',
      description: 'Edit GCP project resources',
      resourceType: 'gcp',
      action: 'write',
      riskLevel: 'medium',
      usedBy: 23,
    },
    {
      id: 3,
      name: 'GCP Project Owner',
      description: 'Full control over GCP project',
      resourceType: 'gcp',
      action: 'admin',
      riskLevel: 'high',
      usedBy: 5,
    },
    {
      id: 4,
      name: 'GitHub Repository Read',
      description: 'Read access to GitHub repositories',
      resourceType: 'github',
      action: 'read',
      riskLevel: 'low',
      usedBy: 67,
    },
    {
      id: 5,
      name: 'Slack Channel Admin',
      description: 'Manage Slack channels',
      resourceType: 'slack',
      action: 'admin',
      riskLevel: 'medium',
      usedBy: 12,
    },
  ]

  const getResourceIcon = (type: string) => {
    switch (type) {
      case 'gcp':
        return <Cloud className="h-5 w-5" />
      case 'github':
        return <Github className="h-5 w-5" />
      case 'slack':
        return <MessageSquare className="h-5 w-5" />
      default:
        return <Key className="h-5 w-5" />
    }
  }

  const getRiskColor = (level: string) => {
    switch (level) {
      case 'high':
        return 'danger'
      case 'medium':
        return 'warning'
      case 'low':
        return 'success'
      default:
        return 'secondary'
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-gray-900 dark:text-white">
            Permissions
          </h1>
          <p className="mt-2 text-sm text-gray-600 dark:text-gray-400">
            Manage granular permissions across all systems
          </p>
        </div>
        <Button>
          <Plus className="h-4 w-4 mr-2" />
          Create Permission
        </Button>
      </div>

      {/* Permission Categories */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <div className="p-2 bg-blue-100 dark:bg-blue-900/20 rounded-lg">
                <Cloud className="h-5 w-5 text-blue-600 dark:text-blue-400" />
              </div>
              <CardTitle className="text-lg">GCP Permissions</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {permissions.filter(p => p.resourceType === 'gcp').length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              Google Cloud Platform permissions
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <div className="p-2 bg-gray-100 dark:bg-gray-900/20 rounded-lg">
                <Github className="h-5 w-5 text-gray-600 dark:text-gray-400" />
              </div>
              <CardTitle className="text-lg">GitHub Permissions</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {permissions.filter(p => p.resourceType === 'github').length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              GitHub repository permissions
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <div className="p-2 bg-purple-100 dark:bg-purple-900/20 rounded-lg">
                <MessageSquare className="h-5 w-5 text-purple-600 dark:text-purple-400" />
              </div>
              <CardTitle className="text-lg">Slack Permissions</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {permissions.filter(p => p.resourceType === 'slack').length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              Slack workspace permissions
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Permissions List */}
      <Card>
        <CardHeader>
          <CardTitle>All Permissions</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {permissions.map((permission) => (
              <div
                key={permission.id}
                className="flex items-center justify-between p-4 border rounded-lg hover:bg-gray-50 dark:hover:bg-gray-800"
              >
                <div className="flex items-center space-x-4">
                  <div className="p-2 bg-gray-100 dark:bg-gray-800 rounded-lg">
                    {getResourceIcon(permission.resourceType)}
                  </div>
                  <div>
                    <h3 className="font-medium text-gray-900 dark:text-white">
                      {permission.name}
                    </h3>
                    <p className="text-sm text-gray-600 dark:text-gray-400">
                      {permission.description}
                    </p>
                    <div className="flex items-center space-x-2 mt-1">
                      <Badge variant="outline" className="text-xs">
                        {permission.resourceType.toUpperCase()}
                      </Badge>
                      <Badge variant="outline" className="text-xs">
                        {permission.action}
                      </Badge>
                    </div>
                  </div>
                </div>
                <div className="flex items-center space-x-4">
                  <div className="text-right">
                    <p className="text-sm font-medium text-gray-900 dark:text-white">
                      {permission.usedBy} users
                    </p>
                    <Badge variant={getRiskColor(permission.riskLevel)} className="text-xs">
                      {permission.riskLevel} risk
                    </Badge>
                  </div>
                  <Button variant="ghost" size="sm">
                    Edit
                  </Button>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
