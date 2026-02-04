import { useState, useCallback } from 'react';
import type {
  CompanyInput,
  WordRoot,
  NameGenerationConfig,
  NameDomainResult,
  NameSearchResult,
} from '../types';

const API_BASE = '/api';

interface ApiState<T> {
  data: T | null;
  loading: boolean;
  error: string | null;
}

export function useGenerateRoots() {
  const [state, setState] = useState<ApiState<WordRoot[]>>({
    data: null,
    loading: false,
    error: null,
  });

  const generateRoots = useCallback(async (input: CompanyInput) => {
    setState({ data: null, loading: true, error: null });
    try {
      const response = await fetch(`${API_BASE}/generate/roots`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(input),
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      setState({ data: data.roots, loading: false, error: null });
      return data.roots;
    } catch (error) {
      const message = error instanceof Error ? error.message : 'Unknown error';
      setState({ data: null, loading: false, error: message });
      throw error;
    }
  }, []);

  return { ...state, generateRoots };
}

export function useGenerateNames() {
  const [state, setState] = useState<ApiState<string[]>>({
    data: null,
    loading: false,
    error: null,
  });

  const generateNames = useCallback(
    async (roots: WordRoot[], config: NameGenerationConfig) => {
      setState({ data: null, loading: true, error: null });
      try {
        const response = await fetch(`${API_BASE}/generate/names`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ roots, config }),
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        setState({ data: data.names, loading: false, error: null });
        return data.names;
      } catch (error) {
        const message = error instanceof Error ? error.message : 'Unknown error';
        setState({ data: null, loading: false, error: message });
        throw error;
      }
    },
    []
  );

  return { ...state, generateNames };
}

export function useCheckDomains() {
  const [state, setState] = useState<ApiState<NameDomainResult[]>>({
    data: null,
    loading: false,
    error: null,
  });

  const checkDomains = useCallback(
    async (names: string[], extensions: string[]) => {
      setState({ data: null, loading: true, error: null });
      try {
        const response = await fetch(`${API_BASE}/domains/check`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ names, extensions }),
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        setState({ data: data.results, loading: false, error: null });
        return data.results;
      } catch (error) {
        const message = error instanceof Error ? error.message : 'Unknown error';
        setState({ data: null, loading: false, error: message });
        throw error;
      }
    },
    []
  );

  return { ...state, checkDomains };
}

export function useSearchCompanies() {
  const [state, setState] = useState<ApiState<NameSearchResult[]>>({
    data: null,
    loading: false,
    error: null,
  });

  const searchCompanies = useCallback(
    async (names: string[], userCompany: CompanyInput, limit: number) => {
      setState({ data: null, loading: true, error: null });
      try {
        const response = await fetch(`${API_BASE}/search/companies`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            names,
            user_company: userCompany,
            limit,
          }),
        });

        if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();
        setState({ data: data.results, loading: false, error: null });
        return data.results;
      } catch (error) {
        const message = error instanceof Error ? error.message : 'Unknown error';
        setState({ data: null, loading: false, error: message });
        throw error;
      }
    },
    []
  );

  return { ...state, searchCompanies };
}
