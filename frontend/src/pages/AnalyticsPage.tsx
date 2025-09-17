import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/Card'
import { Badge } from '@/components/ui/Badge'
import { Button } from '@/components/ui/Button'
import { AlertTriangle, TrendingUp, Users, Shield, Download } from 'lucide-react'
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line,
} from 'recharts'

const COLORS = ['#ef4444', '#f97316', '#eab308', '#22c55e']

export function AnalyticsPage() {
  // Mock data for demonstration
  const unusedPermissions = [
    { name: 'GCP Storage Admin', daysUnused: 92, users: 3, risk: 'high' },
    { name: 'GitHub Admin', daysUnused: 67, users: 2, risk: 'medium' },
    { name: 'Slack Workspace Owner', daysUnused: 45, users: 1, risk: 'high' },
    { name: 'Billing Account Admin', daysUnused: 120, users: 4, risk: 'critical' },
  ]

  const overPrivilegedUsers = [
    { name: 'john.doe@company.com', riskScore: 85, excessivePerms: 5 },
    { name: 'jane.admin@company.com', riskScore: 78, excessivePerms: 4 },
    { name: 'bob.manager@company.com', riskScore: 62, excessivePerms: 3 },
  ]

  const accessPatterns = [
    { hour: '00:00', count: 5 },
    { hour: '06:00', count: 12 },
    { hour: '09:00', count: 45 },
    { hour: '12:00', count: 38 },
    { hour: '15:00', count: 42 },
    { hour: '18:00', count: 28 },
    { hour: '21:00', count: 15 },
    { hour: '23:00', count: 8 },
  ]

  const riskDistribution = [
    { name: 'Critical', value: 5, color: '#ef4444' },
    { name: 'High', value: 12, color: '#f97316' },
    { name: 'Medium', value: 28, color: '#eab308' },
    { name: 'Low', value: 155, color: '#22c55e' },
  ]

  const recommendations = [
    {
      id: 1,
      type: 'security',
      title: 'Remove Unused Admin Permissions',
      description: '4 users have admin permissions not used in 90+ days',
      impact: 'High',
      effort: 'Low',
    },
    {
      id: 2,
      type: 'optimization',
      title: 'Consolidate Similar Roles',
      description: '3 roles have 95% permission overlap',
      impact: 'Medium',
      effort: 'Medium',
    },
    {
      id: 3,
      type: 'compliance',
      title: 'Enable MFA for Privileged Users',
      description: '7 admin users without MFA enabled',
      impact: 'High',
      effort: 'Low',
    },
  ]

  const getRiskColor = (risk: string) => {
    switch (risk) {
      case 'critical':
        return 'bg-red-100 text-red-800 border-red-200'
      case 'high':
        return 'bg-orange-100 text-orange-800 border-orange-200'
      case 'medium':
        return 'bg-yellow-100 text-yellow-800 border-yellow-200'
      case 'low':
        return 'bg-green-100 text-green-800 border-green-200'
      default:
        return 'bg-gray-100 text-gray-800 border-gray-200'
    }
  }

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight text-gray-900 dark:text-white">
            Analytics & Recommendations
          </h1>
          <p className="mt-2 text-sm text-gray-600 dark:text-gray-400">
            Security insights and optimization recommendations
          </p>
        </div>
        <Button variant="outline">
          <Download className="h-4 w-4 mr-2" />
          Export Report
        </Button>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <AlertTriangle className="h-5 w-5 text-red-500" />
              <CardTitle className="text-lg">High Risk Users</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {overPrivilegedUsers.length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              Over-privileged accounts
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <Shield className="h-5 w-5 text-orange-500" />
              <CardTitle className="text-lg">Unused Permissions</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              {unusedPermissions.length}
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              90+ days inactive
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <TrendingUp className="h-5 w-5 text-green-500" />
              <CardTitle className="text-lg">Risk Reduction</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              42%
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              Potential improvement
            </p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="pb-3">
            <div className="flex items-center space-x-2">
              <Users className="h-5 w-5 text-blue-500" />
              <CardTitle className="text-lg">Active Users</CardTitle>
            </div>
          </CardHeader>
          <CardContent>
            <p className="text-2xl font-bold text-gray-900 dark:text-white mb-1">
              142
            </p>
            <p className="text-sm text-gray-600 dark:text-gray-400">
              Last 7 days
            </p>
          </CardContent>
        </Card>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Access Patterns */}
        <Card>
          <CardHeader>
            <CardTitle>Access Patterns</CardTitle>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={accessPatterns}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="hour" />
                <YAxis />
                <Tooltip />
                <Line
                  type="monotone"
                  dataKey="count"
                  stroke="#3b82f6"
                  strokeWidth={2}
                />
              </LineChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>

        {/* Risk Distribution */}
        <Card>
          <CardHeader>
            <CardTitle>Risk Distribution</CardTitle>
          </CardHeader>
          <CardContent>
            <ResponsiveContainer width="100%" height={300}>
              <PieChart>
                <Pie
                  data={riskDistribution}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, value }) => `${name}: ${value}`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {riskDistribution.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip />
              </PieChart>
            </ResponsiveContainer>
          </CardContent>
        </Card>
      </div>

      {/* Unused Permissions */}
      <Card>
        <CardHeader>
          <CardTitle>Unused Permissions</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {unusedPermissions.map((permission, index) => (
              <div
                key={index}
                className="flex items-center justify-between p-4 border rounded-lg"
              >
                <div>
                  <h3 className="font-medium text-gray-900 dark:text-white">
                    {permission.name}
                  </h3>
                  <p className="text-sm text-gray-600 dark:text-gray-400">
                    Not used for {permission.daysUnused} days • {permission.users} users affected
                  </p>
                </div>
                <div className="flex items-center space-x-2">
                  <Badge className={getRiskColor(permission.risk)}>
                    {permission.risk} risk
                  </Badge>
                  <Button variant="outline" size="sm">
                    Review
                  </Button>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Over-privileged Users */}
      <Card>
        <CardHeader>
          <CardTitle>Over-privileged Users</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {overPrivilegedUsers.map((user, index) => (
              <div
                key={index}
                className="flex items-center justify-between p-4 border rounded-lg"
              >
                <div>
                  <h3 className="font-medium text-gray-900 dark:text-white">
                    {user.name}
                  </h3>
                  <p className="text-sm text-gray-600 dark:text-gray-400">
                    {user.excessivePerms} excessive permissions • Risk score: {user.riskScore}/100
                  </p>
                </div>
                <div className="flex items-center space-x-2">
                  <div className="w-24 bg-gray-200 rounded-full h-2">
                    <div
                      className={`h-2 rounded-full ${
                        user.riskScore > 80
                          ? 'bg-red-500'
                          : user.riskScore > 60
                          ? 'bg-orange-500'
                          : 'bg-yellow-500'
                      }`}
                      style={{ width: `${user.riskScore}%` }}
                    ></div>
                  </div>
                  <Button variant="outline" size="sm">
                    Optimize
                  </Button>
                </div>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>

      {/* Recommendations */}
      <Card>
        <CardHeader>
          <CardTitle>Security Recommendations</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {recommendations.map((rec) => (
              <div
                key={rec.id}
                className="flex items-start justify-between p-4 border rounded-lg"
              >
                <div className="flex-1">
                  <div className="flex items-center space-x-2 mb-1">
                    <h3 className="font-medium text-gray-900 dark:text-white">
                      {rec.title}
                    </h3>
                    <Badge variant="outline" className="text-xs">
                      {rec.type}
                    </Badge>
                  </div>
                  <p className="text-sm text-gray-600 dark:text-gray-400 mb-2">
                    {rec.description}
                  </p>
                  <div className="flex items-center space-x-4 text-xs">
                    <span className="text-gray-500">
                      Impact: <span className="font-medium">{rec.impact}</span>
                    </span>
                    <span className="text-gray-500">
                      Effort: <span className="font-medium">{rec.effort}</span>
                    </span>
                  </div>
                </div>
                <Button variant="outline" size="sm">
                  Apply
                </Button>
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
