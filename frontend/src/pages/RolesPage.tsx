import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card'
import { Button } from '@/components/ui/Button'
import { Badge } from '@/components/ui/Badge'
import { Shield, Plus, Settings } from 'lucide-react'

export function RolesPage() {
  // Mock data for demonstration
  const roles = [
    {
      id: 1,
      name: 'Super Admin',
      description: 'Full system access',
      users: 3,
      permissions: 25,
      isSystem: true,
    },
    {
      id: 2,
      name: 'Admin',
      description: 'Administrative access',
      users: 8,
      permissions: 18,
      isSystem: true,
    },
    {
      id: 3,
      name: 'Developer',
      description: 'Development environment access',
      users: 45,
      permissions: 12,
      isSystem: false,
    },
    {
      id: 4,
      name: 'Viewer',
      description: 'Read-only access',
      users: 89,
      permissions: 5,
      isSystem: false,
    },
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-gray-900 dark:text-white">
            Roles
          </h1>
          <p className="mt-2 text-sm text-gray-600 dark:text-gray-400">
            Manage roles and their associated permissions
          </p>
        </div>
        <Button>
          <Plus className="h-4 w-4 mr-2" />
          Create Role
        </Button>
      </div>

      {/* Roles Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {roles.map((role) => (
          <Card key={role.id} className="hover:shadow-lg transition-shadow">
            <CardHeader className="pb-3">
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <div className="p-2 bg-blue-100 dark:bg-blue-900/20 rounded-lg">
                    <Shield className="h-5 w-5 text-blue-600 dark:text-blue-400" />
                  </div>
                  <CardTitle className="text-lg">{role.name}</CardTitle>
                </div>
                {role.isSystem && (
                  <Badge variant="outline" className="text-xs">
                    System
                  </Badge>
                )}
              </div>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-gray-600 dark:text-gray-400 mb-4">
                {role.description}
              </p>
              
              <div className="grid grid-cols-2 gap-4 mb-4">
                <div>
                  <p className="text-2xl font-bold text-gray-900 dark:text-white">
                    {role.users}
                  </p>
                  <p className="text-xs text-gray-500 dark:text-gray-400">Users</p>
                </div>
                <div>
                  <p className="text-2xl font-bold text-gray-900 dark:text-white">
                    {role.permissions}
                  </p>
                  <p className="text-xs text-gray-500 dark:text-gray-400">Permissions</p>
                </div>
              </div>
              
              <div className="flex gap-2">
                <Button variant="outline" size="sm" className="flex-1">
                  <Settings className="h-4 w-4 mr-1" />
                  Configure
                </Button>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Role Matrix */}
      <Card>
        <CardHeader>
          <CardTitle>Role Permission Matrix</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="text-center py-12 text-gray-500 dark:text-gray-400">
            <Shield className="h-12 w-12 mx-auto mb-4 opacity-50" />
            <p>Role permission matrix visualization will be displayed here</p>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
