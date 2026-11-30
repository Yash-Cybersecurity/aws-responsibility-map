import { getCollection } from 'astro:content';

export type CatalogService = {
  id: string;
  name: string;
  description: string;
  category: string;
  sources: { url: string; quote: string; retrieved: string; source_type: string }[];
};

export type Category = { id: string; label: string; order: number };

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
