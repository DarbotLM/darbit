import type {ReactNode} from 'react';
import clsx from 'clsx';
import Heading from '@theme/Heading';
import Link from '@docusaurus/Link';
import styles from './styles.module.css';

type FeatureItem = {
  title: string;
  accent: string;
  description: ReactNode;
  to: string;
};

const FeatureList: FeatureItem[] = [
  {
    title: 'Seven Vision Tasks',
    accent: styles.accentBlue,
    description: (
      <>
        Detection, instance segmentation, semantic segmentation, depth
        estimation, classification, pose estimation, and oriented bounding
        boxes, all through the same <code>TASK MODE ARGS</code> grammar.
      </>
    ),
    to: '/docs/vision-tasks',
  },
  {
    title: 'OCR-Ready Localization',
    accent: styles.accentTeal,
    description: (
      <>
        Fine-tune detection or oriented bounding box models to localize text
        lines and document regions, then hand cropped regions to any
        recognition engine to complete an OCR pipeline.
      </>
    ),
    to: '/docs/ocr',
  },
  {
    title: 'One CLI, One Package',
    accent: styles.accentIndigo,
    description: (
      <>
        <code>darbit</code> and <code>yolo</code> are aliases for the same
        entry point. Train, validate, predict, export, track, and benchmark
        without leaving the terminal.
      </>
    ),
    to: '/docs/cli',
  },
  {
    title: 'Local Platform',
    accent: styles.accentPurple,
    description: (
      <>
        Run <code>darbit serve</code> for local settings, event ingestion,
        webhooks, and model artifact storage, with no cloud account and no
        data leaving your machine.
      </>
    ),
    to: '/docs/local-platform',
  },
  {
    title: 'Layered Architecture',
    accent: styles.accentAmber,
    description: (
      <>
        A model-agnostic engine, family-specific model subclasses, and a
        shared configuration system make adding a task or model family a
        small, well-defined change.
      </>
    ),
    to: '/docs/architecture',
  },
  {
    title: 'Twenty Export Formats',
    accent: styles.accentGreen,
    description: (
      <>
        Export to ONNX, TensorRT, OpenVINO, CoreML, TensorFlow variants,
        LiteRT, and more, so a model trained once deploys anywhere from cloud
        GPUs to edge devices.
      </>
    ),
    to: '/docs/api',
  },
];

function Feature({title, accent, description, to}: FeatureItem) {
  return (
    <div className={clsx('col col--4', styles.featureCol)}>
      <Link to={to} className={styles.featureCard}>
        <span className={clsx(styles.featureAccent, accent)} />
        <Heading as="h3" className={styles.featureTitle}>
          {title}
        </Heading>
        <p className={styles.featureDescription}>{description}</p>
      </Link>
    </div>
  );
}

export default function HomepageFeatures(): ReactNode {
  return (
    <section className={styles.features}>
      <div className="container">
        <div className="row">
          {FeatureList.map((props) => (
            <Feature key={props.title} {...props} />
          ))}
        </div>
      </div>
    </section>
  );
}
