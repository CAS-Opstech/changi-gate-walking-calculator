export default function ErrorMessage({ message }) {
  if (!message) return null;

  return (
    <div className="message error" role="alert">
      {message}
    </div>
  );
}
