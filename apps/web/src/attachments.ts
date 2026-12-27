import { ApiError } from './api';
// id: the folder the host stored the upload in (POST /api/attachments); the host reads it back when the message is sent.
export type Attachment = { id?: string; name: string; kind?: 'pdf' | 'word' | 'excel' | 'image'; thumbnail?: string; page_count: number; pages: { page: number; label?: string; text: string }[]; empty_pages: number[] };
const marker = '\n\n[Taxrora attachment]\n';
const legacyMarker = '\n\n[Taxrora PDF attachment]\n';
export const MAX_ATTACHMENTS = 30;
export function withAttachments(text: string, files: Attachment[]) {
  return files.length ? text + marker + JSON.stringify(files) : text;
}
export function splitAttachments(text: string): { text: string; files: Attachment[] } {
  const delimiter = text.includes(marker) ? marker : legacyMarker;
  const index = text.indexOf(delimiter);
  if (index < 0) return { text, files: [] };
  try {
    const parsed = JSON.parse(text.slice(index + delimiter.length));
    const files: Attachment[] = Array.isArray(parsed) ? parsed : [parsed];                       // messages stored before several files were allowed
    // a file needs its name; pages, where given, must be well formed (a message sent by a script carries only id and name)
    if (!files.every(file => typeof file?.name === 'string' && (file.pages === undefined || (Array.isArray(file.pages) && file.pages.every((p: { page: unknown; text: unknown }) => typeof p?.page === 'number' && typeof p?.text === 'string'))))) return { text, files: [] };
    return { text: text.slice(0, index), files: files.map(file => ({ ...file, pages: file.pages ?? [], page_count: file.page_count ?? 0, empty_pages: file.empty_pages ?? [] })) };
  } catch { return { text, files: [] }; }
}
export async function uploadAttachment(file: File, signal: AbortSignal): Promise<Attachment> {
  if (!/\.(pdf|docx?|xlsx?|png|jpe?g|webp)$/i.test(file.name)) throw new ApiError('attachment_type');
  if (file.size > 10 * 1024 * 1024) throw new ApiError('pdf_too_large');
  const response = await fetch(`/api/attachments?filename=${encodeURIComponent(file.name)}`, {
    method: 'POST', credentials: 'same-origin', signal,
    headers: { 'Content-Type': 'application/octet-stream', 'X-Taxrora-Request': '1' }, body: file,
  });
  if (response.status === 401) window.dispatchEvent(new Event('taxora:unauthorized'));
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new ApiError(typeof data.detail === 'string' ? data.detail : 'pdf_invalid');
  return data;
}
// The upload's failures: the two the host returns (apps/api/server.py, attachment) and pdf_invalid when it returns none.
export const pdfErrors: Record<string, string> = {
  pdf_invalid: 'Unable to read this PDF. Check that the file is valid.',
  pdf_too_large: 'Attachments must be no larger than 10 MB.',
  attachment_type: 'Choose PDF, Word, Excel, or an image (PNG/JPG/WebP).',
};

export function imageThumbnail(file?: Attachment) {
  return file?.kind === 'image' && /^data:image\/jpeg;base64,[A-Za-z0-9+/=]+$/.test(file.thumbnail || '') && file.thumbnail!.length < 13000 ? file.thumbnail : undefined;
}
