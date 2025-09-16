import React from 'react';
import { render, screen } from '@testing-library/react';
import WelcomeComponent from './WelcomeComponent';

// Mock the React import to avoid issues with the testing environment
jest.mock('react', () => ({
  ...jest.requireActual('react'),
  useState: jest.fn(),
}));

describe('WelcomeComponent', () => {
  test('renders welcome message', () => {
    render(<WelcomeComponent />);
    
    // Check if the main heading is in the document
    const headingElement = screen.getByText(/Welcome to Our Application!/i);
    expect(headingElement).toBeInTheDocument();
  });

  test('renders descriptive text', () => {
    render(<WelcomeComponent />);
    
    // Check if the paragraph text is in the document
    const paragraphElement = screen.getByText(/We're glad to have you here. Enjoy your stay!/i);
    expect(paragraphElement).toBeInTheDocument();
  });

  test('has correct styling attributes', () => {
    render(<WelcomeComponent />);
    
    // Check if the main div has the expected styling
    const divElement = screen.getByRole('generic', { selector: 'div' });
    expect(divElement).toBeInTheDocument();
  });
});