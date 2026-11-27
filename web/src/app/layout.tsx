
import type {Metadata} from 'next';
import type {ReactNode} from 'react';
import '../styles/base.css';
import '../styles/tokens.css';
import '../styles/auth.css';
import '../styles/manager-workspace.css';
import '../styles/customer.css';
import '../styles/account.css';

export const metadata:Metadata={
  title:'SmartStock | Laobaan Bangladesh LTD.',
  description:'SmartStock storefront and manager workspace for Laobaan Bangladesh LTD.',
  robots:{index:false,follow:false}, // Do not index incomplete migration routes before N14.
};
export default function RootLayout({children}:Readonly<{children:ReactNode}>) {
  return <html lang="en"><head>
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" />
  </head><body className="shop-page smartstock-home">
    <a className="skip-navigation" href="#main-content">Skip to main content</a>{children}
  </body></html>;
}
