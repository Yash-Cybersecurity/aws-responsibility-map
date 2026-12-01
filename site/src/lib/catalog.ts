import { getCollection } from 'astro:content';

export type CatalogService = {
  id: string;
  name: string;
  description: string;
  category: string;
  sources: { url: string; quote: string; retrieved: string; source_type: string }[];
};

export type Category = { id: string; label: string; order: number };

export type Control = {
  id: string;
  domain: string;
  label: string;
  question: string;
  order: number;
};

export type Domain = {
  id: string;
  label: string;
  short: string;
  order: number;
  controls: Control[];
};

export async function getCatalog(): Promise<{ services: CatalogService[]; categories: Category[] }> {
  const [services, categories] = await Promise.all([
    getCollection('catalog'),
    getCollection('categories'),
  ]);
  return {
    services: services.map(s => ({
      id: s.id,
      name: s.data.name,
      description: s.data.description,
      category: s.data.category,
      sources: s.data.sources,
    })),
    categories: categories
      .map(c => ({ id: c.id, label: c.data.label, order: c.data.order }))
      .sort((a, b) => a.order - b.order),
  };
}

export async function getTaxonomy(): Promise<Domain[]> {
  const [domains, controls] = await Promise.all([
    getCollection('domains'),
    getCollection('controls'),
  ]);
  return domains
    .map(d => ({
      id: d.id,
      label: d.data.label,
      short: d.data.short,
      order: d.data.order,
      controls: controls
        .filter(c => c.data.domain === d.id)
        .map(c => ({ id: c.id, domain: c.data.domain, label: c.data.label, question: c.data.question, order: c.data.order }))
        .sort((a, b) => a.order - b.order),
    }))
    .sort((a, b) => a.order - b.order);
}
