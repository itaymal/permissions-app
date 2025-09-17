import React, { useState, useEffect, createContext, useContext, ReactNode } from 'react'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { authAPI } from '@/lib/api'
import toast from 'react-hot-toast'

interface User {
  id: number
  email: string
  full_name: string
  avatar_url?: string
  is_admin: boolean
  is_active: boolean
  last_login?: string
  created_at: string
}

interface AuthContextType {
  user: User | null
  isLoading: boolean
  login: (idToken: string) => Promise<void>
  logout: () => void
  refreshAuth: () => Promise<void>
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [isLoading, setIsLoading] = useState(true)
  const queryClient = useQueryClient()

  // Get current user query - disabled for simple demo
  const { data: userData, isLoading: userLoading } = useQuery({
    queryKey: ['currentUser'],
    queryFn: authAPI.getCurrentUser,
    enabled: false, // Disabled for simple demo
    retry: false,
  })

  // Login mutation
  const loginMutation = useMutation({
    mutationFn: authAPI.googleAuth,
    onSuccess: (response) => {
      const { access_token, refresh_token, user: userData } = response.data
      localStorage.setItem('access_token', access_token)
      localStorage.setItem('refresh_token', refresh_token)
      setUser(userData)
      queryClient.invalidateQueries({ queryKey: ['currentUser'] })
      toast.success('Successfully logged in!')
    },
    onError: (error: any) => {
      toast.error(error.response?.data?.detail || 'Login failed')
    },
  })

  // Logout mutation
  const logoutMutation = useMutation({
    mutationFn: authAPI.logout,
    onSuccess: () => {
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      setUser(null)
      queryClient.clear()
      toast.success('Successfully logged out')
    },
  })

  const login = async (idToken: string) => {
    // For demo purposes, create a mock user from the token
    const mockUser = {
      id: 1,
      email: idToken.replace('mock-token-', ''),
      full_name: idToken.replace('mock-token-', '').split('@')[0],
      avatar_url: '',
      is_admin: true,
      is_active: true,
      last_login: new Date().toISOString(),
      created_at: new Date().toISOString()
    }
    
    // Store mock token and user data
    localStorage.setItem('access_token', idToken)
    localStorage.setItem('refresh_token', `refresh-${idToken}`)
    setUser(mockUser)
    queryClient.invalidateQueries({ queryKey: ['currentUser'] })
    
    // Show success message
    const userName = mockUser.full_name || mockUser.email.split('@')[0]
    // toast.success(`Welcome back, ${userName}!`)
  }

  const logout = () => {
    logoutMutation.mutate()
  }

  const refreshAuth = async () => {
    const refreshToken = localStorage.getItem('refresh_token')
    if (!refreshToken) {
      setIsLoading(false)
      return
    }

    try {
      const response = await authAPI.refreshToken(refreshToken)
      const { access_token, refresh_token: newRefreshToken, user: userData } = response.data
      localStorage.setItem('access_token', access_token)
      localStorage.setItem('refresh_token', newRefreshToken)
      setUser(userData)
    } catch (error) {
      localStorage.removeItem('access_token')
      localStorage.removeItem('refresh_token')
      setUser(null)
    } finally {
      setIsLoading(false)
    }
  }

  useEffect(() => {
    if (userData?.data) {
      setUser(userData.data)
    }
    if (!userLoading) {
      setIsLoading(false)
    }
  }, [userData, userLoading])

  useEffect(() => {
    const token = localStorage.getItem('access_token')
    if (token && !user) {
      // For demo: recreate user from stored token
      const email = token.replace('mock-token-', '')
      const mockUser = {
        id: 1,
        email: email,
        full_name: email.split('@')[0],
        avatar_url: '',
        is_admin: true,
        is_active: true,
        last_login: new Date().toISOString(),
        created_at: new Date().toISOString()
      }
      setUser(mockUser)
    }
    setIsLoading(false)
  }, [])

  return (
    <AuthContext.Provider value={{
      user,
      isLoading: isLoading || userLoading || loginMutation.isPending,
      login,
      logout,
      refreshAuth,
    }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}
