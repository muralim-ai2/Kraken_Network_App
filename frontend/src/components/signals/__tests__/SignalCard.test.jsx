import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import { describe, it, expect, vi } from 'vitest';
import SignalCard from '../SignalCard';

// Mock API
vi.mock('../../../services/api', () => ({
    default: {
        post: vi.fn().mockResolvedValue({ data: {} })
    }
}));

describe('SignalCard', () => {
    const mockSignal = {
        id: 1,
        content: 'Test signal content',
        author_name: 'Alice',
        created_at: new Date().toISOString(),
        signal_type: 'idea',
        momentum: 'exploring'
    };

    it('renders signal content correctly', () => {
        render(<SignalCard signal={mockSignal} />);
        expect(screen.getByText('Test signal content')).toBeInTheDocument();
        expect(screen.getByText('Alice')).toBeInTheDocument();
    });

    it('shows contribute button', () => {
        render(<SignalCard signal={mockSignal} />);
        expect(screen.getByText('Contribute')).toBeInTheDocument();
    });

    it('opens modal on contribute click', () => {
        render(<SignalCard signal={mockSignal} />);
        const button = screen.getByText('Contribute');
        fireEvent.click(button);
        // Modal should appear (looking for text inside modal)
        expect(screen.getByPlaceholderText(/How can you help/i)).toBeInTheDocument();
    });
});
