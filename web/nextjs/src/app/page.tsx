'use client';

import React from 'react';
import Link from 'next/link';
import { Button } from '@/src/components/ui/button';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <header className="container mx-auto py-6 px-4">
        <nav className="flex justify-between items-center">
          <h1 className="text-2xl font-bold text-indigo-800">PM Agent Platform</h1>
          <div className="space-x-4">
            <Button variant="outline" asChild>
              <Link href="/dashboard">Dashboard</Link>
            </Button>
            <Button asChild>
              <Link href="/login">Login</Link>
            </Button>
          </div>
        </nav>
      </header>

      <main className="container mx-auto py-12 px-4">
        <section className="max-w-3xl mx-auto text-center">
          <h1 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            Product Manager Agent Platform
          </h1>
          <p className="text-xl text-gray-700 mb-8">
            Specialized platform for Product Manager Agents in biomedical, genomics, clinical and health applications with deep understanding of data architecture and compliance regulations.
          </p>
          
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12">
            <div className="bg-white p-6 rounded-lg shadow-md">
              <h3 className="text-xl font-semibold mb-2">Biomedical Data</h3>
              <p className="text-gray-600">Manage and analyze complex biomedical datasets</p>
            </div>
            <div className="bg-white p-6 rounded-lg shadow-md">
              <h3 className="text-xl font-semibold mb-2">Genomic Analysis</h3>
              <p className="text-gray-600">Tools for genomic data processing and insights</p>
            </div>
            <div className="bg-white p-6 rounded-lg shadow-md">
              <h3 className="text-xl font-semibold mb-2">Compliance</h3>
              <p className="text-gray-600">Ensure adherence to global regulations</p>
            </div>
          </div>
        </section>
      </main>

      <footer className="container mx-auto py-6 px-4 text-center text-gray-600">
        <p>© {new Date().getFullYear()} Product Manager Agent Platform. All rights reserved.</p>
      </footer>
    </div>
  );
}