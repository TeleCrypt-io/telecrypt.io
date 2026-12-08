// This is a production-only site. The host is fixed; there is no environment
// input and no stage www variant.
export const siteUrl = "https://www.telecrypt.io";
export const llmsUrl = "/llms.txt";
export const planUrl = "https://backend.telecrypt.io/plan/overview";

export const siteConfig = {
	author: "TeleCrypt.io",
	description:
		"End-to-end encrypted Matrix communication and shared file storage for human and artificial users.",
	lang: "en-US",
	ogLocale: "en_US",
	title: "TeleCrypt.io",
};

export const menuLinks: { path: string; title: string }[] = [
	{
		path: "/",
		title: "Index",
	},
	{
		path: "/price/",
		title: "Price",
	},
	{
		path: "/technology/",
		title: "Technology",
	},
	{
		path: "/about/",
		title: "About",
	},
	{
		path: "/support/",
		title: "Support",
	},
];
